"""Convert one or more documents using a private, short-lived CUDA server."""

import argparse
import http.client
import json
import os
import secrets
import signal
import socket
import subprocess
import sys
import time
from contextlib import suppress
from pathlib import Path

HOST = "127.0.0.1"
INFERENCE = Path(__file__).resolve().parents[1] / "inference"


def parse_args():
    parser = argparse.ArgumentParser(prog="tools/convert", description=__doc__)
    parser.add_argument(
        "inputs", nargs="+", type=Path, help="input files or directories"
    )
    parser.add_argument("-o", "--output", required=True, help="file or batch directory")
    parser.add_argument(
        "-p", "--pages", default="all", help="PDF page range, e.g. 1-5,8"
    )
    parser.add_argument(
        "-f",
        "--format",
        choices=["zip", "markdown", "middle_json"],
        default="zip",
        help="output format (default: zip)",
    )
    parser.add_argument("--tier", choices=["standard", "advanced"], default="standard")
    args = parser.parse_args()
    for path in args.inputs:
        if not path.exists():
            parser.error(f"input not found: {path}")
    return args


def start_server(port, key, vram):
    from mineru.model.registry import vlm_model_repo

    model = vlm_model_repo("vllm").ensure()
    # Match MinerU's vLLM memory budget and repetition control.
    fraction = max(0.1, round(6 / vram, 2))
    env = os.environ.copy()
    env.pop("VIRTUAL_ENV", None)
    env.setdefault("OMP_NUM_THREADS", "1")
    env.setdefault("VLLM_LOGGING_LEVEL", "WARNING")
    env.update(VLLM_HOST_IP=HOST, VLLM_API_KEY=key, VLLM_NO_USAGE_STATS="1")
    # Finish downloads before starting the readiness timer. Launch vLLM
    # directly so we can wait for GPU shutdown even when the client fails.
    subprocess.run(
        ["uv", "sync", "--locked", "--project", INFERENCE], env=env, check=True
    )
    venv = INFERENCE / ".venv"
    env["VIRTUAL_ENV"] = str(venv)
    env["PATH"] = f"{venv}/bin:{env['PATH']}"
    return subprocess.Popen(
        [
            venv / "bin/vllm",
            "serve",
            model,
            f"--host={HOST}",
            f"--port={port}",
            "--allowed-origins=[]",
            "--disable-fastapi-docs",
            "--served-model-name=mineru",
            f"--gpu-memory-utilization={fraction}",
            "--logits-processors=mineru_vl_utils:MinerULogitsProcessor",
            "--uvicorn-log-level=warning",
            "--shutdown-timeout=10",
        ],
        env=env,
        start_new_session=True,
        stdout=sys.stderr,
    )


def wait_for_model(server, port, key):
    deadline = time.monotonic() + 600
    while time.monotonic() < deadline:
        if server.poll() is not None:
            sys.exit(f"vLLM exited during startup (status {server.returncode})")
        conn = http.client.HTTPConnection(HOST, port, timeout=2)
        try:
            conn.request(
                "GET", "/v1/models", headers={"Authorization": f"Bearer {key}"}
            )
            response = conn.getresponse()
            if response.status == 200 and any(
                model["id"] == "mineru" for model in json.load(response)["data"]
            ):
                return
            sys.exit(f"Unexpected vLLM model response (HTTP {response.status})")
        except (ConnectionError, TimeoutError):
            time.sleep(1)
        finally:
            conn.close()
    sys.exit("Timed out waiting for the local vLLM server")


def stop_server(server):
    # Let vLLM drain its own workers before stopping any remaining processes.
    server.terminate()
    try:
        server.wait(timeout=30)
    except subprocess.TimeoutExpired:
        os.killpg(server.pid, signal.SIGKILL)
        server.wait()
    with suppress(ProcessLookupError):
        os.killpg(server.pid, signal.SIGTERM)


def main():
    args = parse_args()
    import torch

    if not torch.cuda.is_available():
        sys.exit(
            "CUDA is required for document conversion. Check nvidia-smi and GPU access."
        )
    with socket.socket() as sock:
        sock.bind((HOST, 0))
        port = sock.getsockname()[1]
    key = secrets.token_hex(32)
    # Configure the client before MinerU first reads its model settings.
    os.environ.pop("MINERU_VL_API_KEY", None)
    os.environ.pop("MINERU_VL_MODEL_NAME", None)
    os.environ.update(
        MINERU_DEVICE_MODE="cuda",
        MINERU_MODEL_SMALL_BACKEND="torch",
        MINERU_MODEL_VLM_SERVER_URL=f"http://{HOST}:{port}",
        MINERU_MODEL_VLM_API_KEY=key,
        MINERU_MODEL_VLM_MODEL="mineru",
        NO_PROXY=HOST,
        no_proxy=HOST,
    )
    from mineru.kit.main import app

    print(
        f"Starting local inference on {torch.cuda.get_device_name(0)}", file=sys.stderr
    )
    vram = torch.cuda.get_device_properties(0).total_memory / 2**30
    server = start_server(port, key, vram)
    try:
        wait_for_model(server, port, key)
        app(
            args=[
                "parse",
                f"--output={args.output}",
                f"--pages={args.pages}",
                f"--format={args.format}",
                f"--tier={args.tier}",
                "--",
                *map(str, args.inputs),
            ]
        )
    finally:
        stop_server(server)


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, lambda signum, frame: sys.exit(128 + signum))
    main()

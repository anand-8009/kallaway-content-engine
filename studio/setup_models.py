#!/usr/bin/env python3
"""
One-time downloader for Kokoro-82M ONNX local English neural TTS weights.
100% free, Apache 2.0 open weights, zero API keys, runs fully offline after download.
"""
from pathlib import Path
import sys
import urllib.request

MODELS_DIR = Path(__file__).resolve().parent / "models"

FILES = {
    "kokoro-v1.0.onnx": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx",
    "voices-v1.0.bin": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin",
}


def download_file(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 1_000_000:
        print(f"[ok] {dest.name} already exists ({dest.stat().st_size / 1e6:.1f} MB)")
        return
    tmp = dest.with_suffix(dest.suffix + ".part")
    print(f"[downloading] {dest.name} ...")

    def progress(block_num: int, block_size: int, total_size: int) -> None:
        if total_size > 0:
            pct = min(100.0, block_num * block_size * 100.0 / total_size)
            mb = (block_num * block_size) / 1e6
            tot_mb = total_size / 1e6
            sys.stdout.write(f"\r  {dest.name}: {pct:5.1f}% ({mb:.1f}/{tot_mb:.1f} MB)")
            sys.stdout.flush()

    urllib.request.urlretrieve(url, tmp, reporthook=progress)
    sys.stdout.write("\n")
    tmp.replace(dest)
    print(f"[done] Saved {dest} ({dest.stat().st_size / 1e6:.1f} MB)")


def ensure_models() -> tuple[Path, Path]:
    for fname, url in FILES.items():
        download_file(url, MODELS_DIR / fname)
    return MODELS_DIR / "kokoro-v1.0.onnx", MODELS_DIR / "voices-v1.0.bin"


if __name__ == "__main__":
    ensure_models()
    print("[ready] Local Kokoro-82M neural TTS models are ready.")

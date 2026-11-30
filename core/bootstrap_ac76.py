# CorelDRAW Graphics Suite (v2.8.3) — Portable Workspace Helper (build ac761497)
import json
import os
import platform

APP_METADATA = {
    "name": "CorelDRAW Graphics Suite",
    "version": "v2.8.3",
    "build_id": "ac761497",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]

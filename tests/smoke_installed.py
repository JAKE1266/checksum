from __future__ import annotations

import hashlib
import importlib.metadata
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import checksum


def main() -> None:
    assert checksum.__version__ == "1.0.1"
    dist = importlib.metadata.distribution("checksum")
    assert dist.version == "1.0.1"
    assert dist.metadata["Requires-Python"] == ">=3.9"
    assert not dist.requires
    module = Path(checksum.__file__).resolve()
    assert "site-packages" in module.parts, module
    scripts = [Path(sys.executable).with_name("checksum.exe")]
    if os.name != "nt":
        scripts.append(Path(sys.executable).with_name("checksum"))
    else:
        scripts.append(Path(sys.executable).parent / "Scripts" / "checksum.exe")
    assert any(path.is_file() for path in scripts), scripts

    env = os.environ.copy()
    env["PYTHONPATH"] = ""
    env["PYTHONIOENCODING"] = "cp1252:strict"
    help_result = subprocess.run(
        [sys.executable, "-m", "checksum", "--help"], env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    assert help_result.returncode == 0, help_result.stderr.decode("utf-8", "replace")
    assert "零依赖" in help_result.stdout.decode("utf-8")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        source = root / "release.zip\u00a0"
        source.write_bytes(b"Hello\x00\xff")
        manifest = root / "checksums.sha256"
        generated = subprocess.run(
            [sys.executable, "-m", "checksum", "gen", str(source), "-o", str(manifest)],
            env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        assert generated.returncode == 0, generated.stderr.decode("utf-8", "replace")
        verified = subprocess.run(
            [sys.executable, "-m", "checksum", "verify", str(manifest), "--json"],
            env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        assert verified.returncode == 0, verified.stderr.decode("utf-8", "replace")
        report = json.loads(verified.stdout.decode("utf-8"))
        assert report["ok"] and report["checked"] == 1, report
        expected = hashlib.sha256(source.read_bytes()).hexdigest()
        assert expected in manifest.read_text(encoding="utf-8")

    print("checksum installed smoke: OK")


if __name__ == "__main__":
    main()

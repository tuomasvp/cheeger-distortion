"""Reproducible archive in the directory containing this script."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZipInfo, ZIP_STORED

base = Path(__file__).resolve().parent
files = ["Cheeger_Distortion.md", "verify.py", "replay.py", "package.py", "exact.txt", "README.md"]


def digest(name):
    return sha256((base / name).read_bytes()).hexdigest()


(base / "SHA256SUMS").write_bytes("".join(f"{digest(f)}  {f}\n" for f in files).encode("ascii"))
archive = "Cheeger_Distortion_Replay.zip"
with ZipFile(base / archive, "w") as z:
    for f in files + ["SHA256SUMS"]:
        i = ZipInfo(f, (2026, 12, 22, 12, 0, 0))
        i.create_system = 3
        i.external_attr = 0o100644 << 16
        i.compress_type = ZIP_STORED
        z.writestr(i, (base / f).read_bytes())
print(digest(archive), archive)

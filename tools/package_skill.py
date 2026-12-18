"""Create a portable English Input Coach skill ZIP using the standard library."""

from pathlib import Path
import argparse
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FOLDER = "english-input-coach"
FILES = ("SKILL.md", "README.md", "CHANGELOG.md", "scripts/speak.py")


def package(version: str, output_dir: Path) -> Path:
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+){1,2}", version):
        raise ValueError("Version must be numeric, e.g. 1.2")
    sources = {name: (ROOT / name).read_bytes() for name in FILES}
    metadata = sources["SKILL.md"].decode("utf-8").split("---", 2)
    if len(metadata) != 3 or not re.search(
        r"^name: english-input-coach$", metadata[1], re.MULTILINE
    ) or not re.search(r"^description: \S", metadata[1], re.MULTILINE):
        raise ValueError("Missing expected Skill name or description")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / f"{FOLDER}-v{version}.zip"
    with zipfile.ZipFile(target, "w") as archive:
        for name, data in sources.items():
            entry = zipfile.ZipInfo(f"{FOLDER}/{name}", date_time=(1980, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, data, compresslevel=9)
    with zipfile.ZipFile(target) as archive:
        if archive.testzip() is not None:
            raise ValueError("ZIP integrity check failed")
        if set(archive.namelist()) != {f"{FOLDER}/{name}" for name in sources}:
            raise ValueError("ZIP structure check failed")
        if any(archive.read(f"{FOLDER}/{name}") != data for name, data in sources.items()):
            raise ValueError("ZIP content differs from source")
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.3.0")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    print(package(args.version, args.output_dir).resolve())

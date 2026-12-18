"""Build the generic English Input Coach ZIP using only the standard library."""
import argparse
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FOLDER = "english-input-coach"
VERSION = "1.4.0"
FILES = ("SKILL.md", "README.md", "CHANGELOG.md", "LICENSE")


def package(version: str, output_dir: Path) -> Path:
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("Version must have three numeric components, e.g. 1.4.0")
    sources = {name: (ROOT / name).read_bytes() for name in FILES}
    parts = sources["SKILL.md"].decode("utf-8").split("---", 2)
    if len(parts) != 3 or not re.search(
        r"^name: english-input-coach$", parts[1], re.MULTILINE
    ) or not re.search(r"^description: \S", parts[1], re.MULTILINE):
        raise ValueError("Missing expected generic Skill name or description")
    if "### User-initiated playback-only follow-up" not in parts[2]:
        raise ValueError("The native pronunciation follow-up instructions are missing")
    if f"V{version}" not in sources["README.md"].decode("utf-8"):
        raise ValueError("Sync the README version before packaging")
    if not sources["LICENSE"].startswith(b"MIT License"):
        raise ValueError("License missing or inconsistent")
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
            raise ValueError("Unexpected ZIP contents")
        if any(archive.read(f"{FOLDER}/{name}") != data for name, data in sources.items()):
            raise ValueError("ZIP source content mismatch")
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default=VERSION)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    print(package(args.version, args.output_dir).resolve())

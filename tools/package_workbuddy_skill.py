"""Build the WorkBuddy publication package without changing the generic Skill."""

import argparse
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = "english-input-coach"
VARIANT = ROOT / "platforms" / "workbuddy" / FOLDER
FILES = ("SKILL.md", "README.md", "CHANGELOG.md", "scripts/speak.py")
REQUIRED = (
    "name", "display_name", "display_name_en", "description",
    "description_zh", "description_en", "version", "author",
)


def package(output_dir: Path) -> Path:
    sources = {name: (VARIANT / name).read_bytes() for name in FILES}
    variant = sources["SKILL.md"].decode("utf-8")
    generic = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not variant.startswith("---\n"):
        raise ValueError("Missing WorkBuddy YAML frontmatter.")
    _, header, body = variant.split("---", 2)
    if body != generic.split("---", 2)[2]:
        raise ValueError("WorkBuddy instructions differ from the generic Skill; sync first.")
    if sources["scripts/speak.py"] != (ROOT / "scripts/speak.py").read_bytes():
        raise ValueError("WorkBuddy speech helper differs from the generic Skill; sync first.")
    fields = {}
    for key in REQUIRED:
        match = re.search(rf"^{re.escape(key)}: (.+)$", header, re.MULTILINE)
        if not match:
            raise ValueError(f"Missing WorkBuddy field: {key}")
        # The publishing template uses JSON-compatible quoted YAML strings.
        value = json.loads(match.group(1))
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Invalid WorkBuddy field: {key}")
        fields[key] = value
    if fields["name"] != FOLDER or not re.fullmatch(r"\d+\.\d+\.\d+", fields["version"]):
        raise ValueError("Invalid Skill identifier or version.")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / f'{FOLDER}-workbuddy-v{fields["version"]}.zip'
    with zipfile.ZipFile(target, "w") as archive:
        for name, data in sources.items():
            entry = zipfile.ZipInfo(f"{FOLDER}/{name}", date_time=(1980, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, data, compresslevel=9)
    with zipfile.ZipFile(target) as archive:
        if archive.testzip() is not None or set(archive.namelist()) != {
            f"{FOLDER}/{name}" for name in sources
        }:
            raise ValueError("ZIP integrity or structure validation failed.")
        if any(archive.read(f"{FOLDER}/{name}") != data for name, data in sources.items()):
            raise ValueError("ZIP content differs from WorkBuddy source.")
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    print(package(args.output_dir).resolve())

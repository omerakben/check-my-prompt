"""Check the skill, stamp its version, and write the upload zips.

Standard library only (Python 3.11 or later):

    python3 build.py          # check, write references/build-info.md and downloads/*.zip
    python3 build.py --check  # check only; fails if the stamp or the zips are out of date
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAME = "check-my-prompt"
SKILL = ROOT / "skills" / NAME
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
STAMP = "references/build-info.md"
# The strictest limits any assistant we target documents, so one skill folder passes everywhere.
NAME_PATTERN, NAME_MAX, DESCRIPTION_MAX, SKILL_MAX_CHARS = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$"), 64, 200, 20_000
ZIP_TIME = (2020, 1, 1, 0, 0, 0)  # fixed, so the same text always gives the same zip


def frontmatter(text: str) -> dict[str, str]:
    found = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    if not found:
        raise SystemExit("SKILL.md must start with a front matter block between --- lines")
    return dict(line.split(": ", 1) for line in found.group(1).splitlines() if ": " in line)


def problems(text: str) -> list[str]:
    meta, found = frontmatter(text), []
    if meta.get("name") != NAME or not NAME_PATTERN.match(NAME) or len(NAME) > NAME_MAX:
        found.append(f"name must be {NAME}")
    description = meta.get("description", "")
    if not description or len(description) > DESCRIPTION_MAX:
        found.append(f"description must be 1 to {DESCRIPTION_MAX} characters, not {len(description)}")
    if re.search(r":\s|\s#|^[\"'\[\]{}>|*&!%@`#-]", description):
        found.append("description holds a character some YAML readers treat specially")
    if len(text) > SKILL_MAX_CHARS:
        found.append(f"SKILL.md is {len(text)} characters; the limit is {SKILL_MAX_CHARS}")
    return found


def stamp(text: str, version: str) -> str:
    marker = hashlib.sha256(f"{version}\n{text}".encode("utf-8")).hexdigest()[:8]
    return f"version: {version}\nmarker: {marker}\n"


def zipped(files: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(files):
            info = zipfile.ZipInfo(path, ZIP_TIME)
            info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            archive.writestr(info, files[path])
    return buffer.getvalue()


def outputs() -> dict[Path, bytes]:
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    found = problems(text)
    if found:
        raise SystemExit("\n".join(found))
    version = json.loads(PLUGIN.read_text(encoding="utf-8"))["version"]
    notice = "# MIT License\n\n" + (ROOT / "LICENSE").read_text(encoding="utf-8").split("\n", 2)[2]  # the notice travels with every copy
    files = {"SKILL.md": text.encode("utf-8"), STAMP: stamp(text, version).encode("utf-8"), "LICENSE.md": notice.encode("utf-8")}
    return {
        SKILL / STAMP: files[STAMP],
        SKILL / "LICENSE.md": files["LICENSE.md"],
        # Claude and ChatGPT take a zip that holds the skill's folder; Microsoft 365 Copilot wants SKILL.md at the top.
        ROOT / "downloads" / f"{NAME}.zip": zipped({f"{NAME}/{path}": data for path, data in files.items()}),
        ROOT / "downloads" / f"{NAME}-copilot.zip": zipped(files),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale = []
    for path, data in outputs().items():
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            print("wrote", path.relative_to(ROOT))
    if stale:
        print("out of date, run python3 build.py:", ", ".join(stale))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Put a Fono release's notes in the app's changelog.

Usage: changelog.py VERSION NOTES_FILE

Home Assistant shows fono/CHANGELOG.md in the update dialog, from the entry of
the new version down to the entry of the installed one.

With an empty NOTES_FILE the entry only links to the release. Such an entry is
filled in when the script runs again with notes; any other entry is left alone,
so edits by hand survive.
"""

import re
import sys
from pathlib import Path

CHANGELOG = Path(__file__).resolve().parents[2] / "fono" / "CHANGELOG.md"


def update(changelog: str, version: str, notes: str) -> str:
    url = f"https://github.com/bogdanr/fono/releases/tag/v{version}"
    link_only = f"- Runs Fono {version}. See its [release notes]({url})."

    notes = notes.replace("\r\n", "\n")
    # GitHub adds this line; the link to the release leads there too.
    notes = re.sub(r"^\*\*Full Changelog\*\*:.*$", "", notes, flags=re.M).strip()
    body = link_only
    if notes:
        body = f"Runs Fono {version}.\n\n{notes}\n\n[Fono {version} on GitHub]({url})"
    entry = f"## {version}\n\n{body}\n"

    if not re.search(rf"^## {re.escape(version)}$", changelog, re.M):
        title, _, rest = changelog.partition("\n")
        return f"{title}\n\n{entry}\n{rest.lstrip()}"
    return changelog.replace(f"## {version}\n\n{link_only}\n", entry)


if __name__ == "__main__":
    version, notes_file = sys.argv[1:]
    notes = Path(notes_file).read_bytes().decode("utf-8")
    old = CHANGELOG.read_text(encoding="utf-8")
    CHANGELOG.write_text(update(old, version, notes), encoding="utf-8")

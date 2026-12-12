#!/usr/bin/env python3
"""Generate or check the applicability index for the test capability catalogue."""

import argparse
from pathlib import Path
import re


REFERENCES = Path(__file__).resolve().parents[1] / "references"
ENTRY = re.compile(
    r'### (?P<number>\d+)\. `(?P<capability>[a-z_]+)` — .+$',
    re.MULTILINE,
)
INTRO = """# Capability applicability index

This generated index is a first pass through the [full catalogue](catalogue.md).
Read its [cross-cutting scientific and reference checks](catalogue.md#cross-cutting-scientific-and-reference-checks)
for every adoption. Use requirements, failure boundaries, consequences and available
environments to review each row. Follow the link to the full entry before choosing,
deferring or running a relevant or uncertain capability. The full catalogue defines
construction, evidence and acceptance. No scope or intensity grants permission.

When an entry changes, regenerate this file with
`python3 rb-build-test-suite/scripts/update_catalogue_index.py`.

| Capability | Applicability | Scope and cost | Authority |
| --- | --- | --- | --- |
"""


def entry_field(body: str, label: str) -> str:
    prefix = f"- **{label}:** "
    values = [line[len(prefix):] for line in body.splitlines() if line.startswith(prefix)]
    if len(values) != 1:
        raise ValueError(f"Expected exactly one '{label}' field in the entry")
    return values[0]


def render_index(catalogue: str) -> str:
    entries = list(ENTRY.finditer(catalogue))
    if [int(entry["number"]) for entry in entries] != list(range(1, 44)):
        raise ValueError("Expected 43 numbered catalogue entries with explicit anchors")
    if len({entry["capability"] for entry in entries}) != len(entries):
        raise ValueError("Catalogue capability IDs must be unique")

    rows = []
    for index, entry in enumerate(entries):
        capability = entry["capability"]
        anchor = f'<a id="capability-{capability}"></a>\n\n'
        if not catalogue[:entry.start()].endswith(anchor):
            raise ValueError(f"Anchor for {capability!r} must be capability-{capability}")
        end = entries[index + 1].start() if index + 1 < len(entries) else len(catalogue)
        body = catalogue[entry.end():end]
        applicability = entry_field(body, "Purpose/applicability")
        scope = entry_field(body, "Scope/cost/profile").split(". ", 1)[0].rstrip(".") + "."
        authority = entry_field(body, "Authority/automation")
        # Omit only a complete trailing list of automation types. Preserve
        # inline examples and any unfamiliar suffix in the authority text.
        rule, _, suffix = authority.rpartition(". ")
        labels = {"`executable`", "`observation`", "`procedure`", "`agent_review`", "`human_review`"}
        if rule and suffix.endswith(".") and set(suffix[:-1].split(", ")) <= labels:
            authority = rule + "."
        link = f"[`{capability}`](catalogue.md#capability-{capability})"
        cells = (link, applicability, scope, authority)
        rows.append("| " + " | ".join(cell.replace("|", "\\|") for cell in cells) + " |")
    return INTRO + "\n".join(rows) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the saved index differs")
    args = parser.parse_args()

    try:
        index = render_index((REFERENCES / "catalogue.md").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Cannot read catalogue: {error}\n")

    path = REFERENCES / "catalogue-index.md"
    if args.check:
        if not path.is_file() or path.read_text(encoding="utf-8") != index:
            parser.exit(1, "Catalogue index is out of date. Run update_catalogue_index.py.\n")
    else:
        path.write_text(index, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

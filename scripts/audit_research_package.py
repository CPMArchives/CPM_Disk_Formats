#!/usr/bin/env python3
"""Audit a privately held package; print counts/hashes, never source contents.

Usage: python scripts/audit_research_package.py /private/path/to/temp
The input directory is not copied into the repository.
"""
import argparse
import collections
import hashlib
import json
import re
import struct
from pathlib import Path

EXPECTED = {
    "ChangeLog", "cpmdisks.def", "diskdefs-2.24", "diskdefs-consolidated",
    "diskdefs-consolidated-formatted", "diskdefs-merge-report.txt",
    "diskdefs-research", "diskdefs.22disk", "diskdefs.5", "diskdefs.5.in",
    "diskdefs.cpmtools", "DISKS.FDF", "dsksgeom.c", "libdsk.h", "libdsk.txt",
    "libdskrc.5", "libdskrc.sample", "maslin-index.html", "sysdiskd-1995",
    "sysdiskd-1997",
}


def stanzas(text):
    """Split on active headers, so malformed upstream trsi is observable."""
    matches = list(re.finditer(r"^diskdef\s+(\S+)[^\n]*\n", text, re.M))
    result = {}
    for i, match in enumerate(matches):
        name = match[1]
        if name in result:
            raise ValueError(f"duplicate active identifier: {name}")
        body = text[match.end():matches[i + 1].start() if i + 1 < len(matches) else len(text)]
        directives = []
        ends = 0
        for line in body.splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith(("#", ";")):
                continue
            if re.match(r"end(?:\s|$)", stripped):
                ends += 1
                break
            directives.append(re.split(r"[#;]", stripped, maxsplit=1)[0].strip())
        result[name] = {"directives": directives, "terminated": ends == 1}
    return result


def audit(root):
    actual = {p.name for p in root.iterdir() if p.is_file()}
    if actual != EXPECTED:
        raise ValueError(f"package names differ: missing={EXPECTED-actual}, extra={actual-EXPECTED}")
    inventory = []
    texts = {}
    for name in sorted(EXPECTED):
        raw = (root / name).read_bytes()
        text = raw.decode("utf-8", errors="replace")
        texts[name] = text
        inventory.append({"name": name, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
    counts = {}
    parsed = {}
    for name in ("diskdefs-2.24", "diskdefs.cpmtools", "diskdefs.22disk",
                 "diskdefs-consolidated", "diskdefs-consolidated-formatted", "diskdefs-research"):
        entries = parsed[name] = stanzas(texts[name])
        counts[name] = {
            "active_headers": len(entries),
            "unterminated": [k for k, v in entries.items() if not v["terminated"]],
            "commented_headers": len(re.findall(r"^#\s*diskdef\s+", texts[name], re.M)),
        }
    expected_active = [147, 131, 254, 341, 341, 0]
    assert [v["active_headers"] for v in counts.values()] == expected_active
    assert counts["diskdefs.22disk"]["commented_headers"] == 229
    assert counts["diskdefs-research"]["commented_headers"] == 229
    for source in ("diskdefs-2.24", "diskdefs.cpmtools"):
        assert counts[source]["unterminated"] == ["trsi"]
    before, after = parsed["diskdefs-consolidated"], parsed["diskdefs-consolidated-formatted"]
    assert before == after, "formatting changed active directives"
    upstream_changes = [name for name, value in parsed["diskdefs-2.24"].items()
                        if value["directives"] != after[name]["directives"]]
    restored = set(parsed["diskdefs.cpmtools"]) - set(parsed["diskdefs-2.24"])
    assert restored == {"vt180"}
    mappings = re.findall(r"^(22disk-\S+) -> (\S+)$", texts["diskdefs-merge-report.txt"], re.M)
    assert len(mappings) == len({key for key, _ in mappings}) == 61
    canonical_imports = {name for name in after if name.startswith("22disk-")}
    assert len(canonical_imports) == 193
    assert set(parsed["diskdefs.22disk"]) == canonical_imports | {key for key, _ in mappings}
    assert sum(not value.startswith("22disk-") for _, value in mappings) == 31
    raw = (root / "cpmdisks.def").read_bytes()
    magic, count = struct.unpack_from("<HH", raw)
    assert magic == 0x9ECA and count == 483
    index = [struct.unpack_from("<4sI72s", raw, 4 + 80 * i)[:2] for i in range(count)]
    offsets = [row[1] for row in index]
    assert len(set(offsets)) == count
    assert offsets == sorted(offsets) and min(offsets) >= 4 + 80 * count and max(offsets) < len(raw)
    ids = [row[0].rstrip(b"\0").decode("ascii") for row in index]
    duplicates = {key: value for key, value in collections.Counter(ids).items() if value > 1}
    table = texts["dsksgeom.c"].split("static DSK_NAMEDGEOM stdg[] =", 1)[1].split("\n};", 1)[0]
    geom_names = re.findall(r'\{\s*"([^\"]+)"\s*,', table)
    return {
        "inventory": inventory, "counts": counts,
        "indexed_22disk": {"records": count, "unique_ids": len(set(ids)), "duplicate_ids": duplicates},
        "libdsk": {"table_rows": len(geom_names), "distinct_names": len(set(geom_names)),
                   "sample_sections": len(re.findall(r"^\[", texts["libdskrc.sample"], re.M))},
        "restored_older_identifiers": sorted(restored),
        "consolidated_changed_upstream_directives": upstream_changes,
        "consolidated_formatting_preserves_active_directives": True,
        "converted_active_accounting": {"canonical_added": 193, "aliases_to_upstream": 31,
                                        "aliases_to_converted": 30, "complete_coverage": True},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    args = parser.parse_args()
    print(json.dumps(audit(args.package), indent=2) + "\n", end="")

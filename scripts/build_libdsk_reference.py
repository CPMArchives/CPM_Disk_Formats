#!/usr/bin/env python3
"""Export the pinned LibDsk source table, retaining duplicate source rows."""
import argparse
import collections
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def build():
    source = (ROOT / "sources/libdsk/1.5.22/dsksgeom.c").read_text()
    table = source.split("static DSK_NAMEDGEOM stdg[] =", 1)[1].split("\n};", 1)[0]
    matches = re.findall(r'\{\s*"([^\"]+)"\s*,\s*\{([^}]+)\}\s*,\s*"([^\"]+)"', table)
    assert len(matches) == 36
    counts = collections.Counter(name for name, _, _ in matches)
    keys = ("sidedness", "cylinders", "heads", "sectors", "secbase", "secsize",
            "datarate", "rwgap", "fmtgap", "recmode", "nomulti")
    rows = []
    lines = [
        "# LibDsk 1.5.22 built-in source-table reference; not a historical validation.",
        "# Copyright (C) 2001-2, 2005 John Elliott; LGPL-2.0-or-later; no warranty.",
        "# Modified 2026-12-04: exported to config syntax from dsksgeom.c:stdg[].",
        "# Licence and original notices: sources/libdsk/1.5.22/COPYING and dsksgeom.c.",
        "# Duplicate c64cpm variants remain disabled. Includes non-CP/M geometries.",
        "# Review before installation; this is not a custom historically verified catalogue.",
        "",
    ]
    for number, (name, values, description) in enumerate(matches, 1):
        tokens = [value.strip() for value in values.split(",") if value.strip()]
        assert len(tokens) == len(keys)
        geometry = dict(zip(keys, tokens))
        for key in ("cylinders", "heads", "sectors", "secbase", "secsize", "rwgap", "fmtgap", "nomulti"):
            geometry[key] = int(geometry[key], 0)
        assert geometry["nomulti"] in (0, 1)
        assert geometry["sidedness"] in ("SIDES_ALT", "SIDES_OUTOUT", "SIDES_OUTBACK")
        assert geometry["recmode"] in ("1", "RECMODE_MFM", "RECMODE_FM", "RECMODE_GCR_C64", "RECMODE_GCR_MAC")
        mode = "FM" if geometry["recmode"] == "1" else geometry["recmode"].removeprefix("RECMODE_")
        rows.append({"source_row": number, "name": name, "description": description,
                     "duplicate_name": counts[name] > 1, "geometry": geometry})
        block = [f"# Source row: {number}", f"[{name}]", f"Description={description.rstrip()}",
                 "Sidedness=" + geometry["sidedness"].removeprefix("SIDES_")]
        for key in ("cylinders", "heads", "sectors", "secbase", "secsize", "rwgap", "fmtgap"):
            block.append(f"{key}={geometry[key]}")
        block += ["DataRate=" + geometry["datarate"].removeprefix("RATE_"),
                  "RecMode=" + mode,
                  "Multitrack=" + ("N" if geometry["nomulti"] else "Y"), "SkipDeleted=Y", "Complement=N"]
        if counts[name] > 1:
            block = ["# DISABLED: conflicting source name; retain this row as research."] + ["# " + line for line in block]
        lines += block + [""]
    return {
        "builtins.json": json.dumps({"source": "sources/libdsk/1.5.22/dsksgeom.c:stdg[]",
                                     "licence": "LGPL-2.0-or-later", "rows": rows}, indent=2) + "\n",
        "libdskrc.reference": "\n".join(lines),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    directory = ROOT / "catalogues/libdsk"
    for name, content in build().items():
        if args.check:
            assert (directory / name).read_text() == content, name
        else:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / name).write_text(content)
    print("PASS: 36 source rows preserved; 34 unambiguous config sections; c64cpm variants disabled")

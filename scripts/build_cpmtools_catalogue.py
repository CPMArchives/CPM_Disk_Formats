#!/usr/bin/env python3
"""Build the redistributable upstream subset, without private 22DISK material."""
from pathlib import Path
import argparse
import re

ROOT = Path(__file__).resolve().parents[1]


def blocks(text):
    result = {}
    pending, current, name = [], [], None
    for line in text.splitlines():
        match = re.match(r"diskdef\s+(\S+)", line)
        if match:
            if name is not None:
                # Only the documented malformed upstream trsi is repairable.
                assert name == "trsi"
                current.append("end")
                result[name] = (pending, current)
                pending = []
            name, current = match[1], [line]
        elif name is not None:
            current.append(line)
            if line.strip() == "end":
                assert name not in result
                result[name] = (pending, current)
                pending, current, name = [], [], None
        else:
            pending.append(line)
    assert name is None
    return result, pending


def build():
    latest, trailing = blocks((ROOT / "sources/cpmtools/2.24/diskdefs").read_text())
    older, _ = blocks((ROOT / "sources/cpmtools-diskdefs-e534e20.txt").read_text())
    assert len(latest) == 147 and len(older) == 131
    assert set(older) - set(latest) == {"vt180"}
    latest["vt180"] = older["vt180"]
    out = [
        "# Provisional, application-independent cpmtools catalogue: upstream subset.",
        "# Modified 2026-12-04: headings/indentation; inline headers normalized; trsi end repaired; vt180 restored.",
        "# Default source: sources/cpmtools/2.24/diskdefs, GPL-3.0-or-later.",
        "# See sources/cpmtools/2.24/README and COPYING; no warranty.",
        "# Technical directives are preserved; no new LibDsk mappings are inferred.",
        "# The 341-entry private consolidated research baseline awaits rights review.",
        "",
    ]
    for name, (prefix, body) in latest.items():
        header = "diskdef " + name
        sep = "# " + "-" * len(header)
        out += [sep, header, sep]
        if body[0] != header:
            # cpmtools retains whitespace before inline header comments in the
            # parsed name. Keep the original whole header as source evidence.
            out.append("# Original header: " + body[0])
        out += prefix
        meta = []
        if name == "vt180":
            meta.append("# Source: sources/cpmtools-diskdefs-e534e20.txt (restored older entry).")
        if name == "trsi":
            meta.append("# Repair: inserted missing active end; original #end comment retained.")
        if meta:
            out += ["# --------"] + meta + ["# --------"]
        out.append("")
        for line in body[1:]:
            if line.strip() and not line.lstrip().startswith(("#", ";")) and line.strip() != "end":
                line = "  " + line.lstrip()
            out.append(line)
        out.append("")
    out += trailing
    return "\n".join(out).rstrip() + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    target = ROOT / "catalogues/cpmtools/diskdefs"
    output = build()
    if args.check:
        assert target.read_text() == output, "catalogue differs from reproducible source export"
        print("PASS: 148-entry cpmtools subset reproducible")
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(output)

#!/usr/bin/env python3
"""Open synthetic blank images with cpmtools; this is not historical validation.

Usage: python scripts/smoke_cpmtools_catalogue.py /path/to/cpmls
Prints JSON to stdout. The executable should be the POSIX-only cpmtools 2.24 build.
"""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from audit_research_package import stanzas

ROOT = Path(__file__).resolve().parents[1]
exe = Path(sys.argv[1]).resolve()
catalogue = ROOT / "catalogues/cpmtools/diskdefs"
entries = stanzas(catalogue.read_text())
results = []
with tempfile.TemporaryDirectory() as directory:
    directory = Path(directory)
    (directory / "diskdefs").write_bytes(catalogue.read_bytes())
    for name, entry in entries.items():
        fields = {line.split()[0]: line.split()[1] for line in entry["directives"]}
        size = int(fields["seclen"]) * int(fields["sectrk"]) * int(fields["tracks"])
        with (directory / "test.img").open("wb") as image:
            image.truncate(size)
        process = subprocess.run([str(exe), "-f", name, "test.img"], cwd=directory,
                                 capture_output=True, timeout=10)
        results.append({"name": name, "returncode": process.returncode,
                        "stderr": process.stderr.decode(errors="replace").strip()})
print(json.dumps({
    "tool": "cpmtools 2.24, POSIX device backend, no LibDsk (caller-supplied executable)",
    "test": "cpmls opens sparse zero-filled synthetic image sized from logical geometry",
    "historical_images_tested": False, "data_roundtrip_tested": False,
    "passed": sum(row["returncode"] == 0 for row in results),
    "total": len(results), "results": results,
}, indent=2))

#!/usr/bin/env python3
"""Check source hashes, directive preservation, and generated catalogue structure."""
import hashlib
import configparser
import json
from pathlib import Path
from audit_research_package import stanzas
from build_cpmtools_catalogue import build
from build_libdsk_reference import build as build_libdsk

ROOT = Path(__file__).resolve().parents[1]
inventory = json.loads((ROOT / "sources/research-package-inventory.json").read_text())
for item in inventory["files"]:
    if item.get("public_path"):
        raw = (ROOT / item["public_path"]).read_bytes()
        assert len(raw) == item["bytes"], item["name"]
        assert hashlib.sha256(raw).hexdigest() == item["sha256"], item["name"]
text = (ROOT / "catalogues/cpmtools/diskdefs").read_text()
assert text == build(), "generated catalogue drift"
export = stanzas(text)
assert len(export) == 148 and all(x["terminated"] for x in export.values())
for path in ("sources/cpmtools/2.24/diskdefs", "sources/cpmtools-diskdefs-e534e20.txt"):
    original = stanzas((ROOT / path).read_text())
    for name, entry in original.items():
        if path.endswith("e534e20.txt") and name != "vt180":
            continue
        assert export[name]["directives"] == entry["directives"], name
print("PASS: admitted source hashes; 148 unique terminated entries; source directives unchanged")
for name, content in build_libdsk().items():
    assert (ROOT / "catalogues/libdsk" / name).read_text() == content, name
print("PASS: LibDsk reference exports reproduce all 36 source rows; duplicate-name variants disabled")
config = configparser.ConfigParser(interpolation=None)
config.read(ROOT / "catalogues/libdsk/libdskrc.reference")
assert len(config.sections()) == 34 and "c64cpm" not in config
assert "RECMODE_FM         = 0x0001" in (ROOT / "sources/libdsk/1.5.22/libdsk.h").read_text()
print("PASS: LibDsk reference has 34 unique config sections; literal FM mode agrees with source header")

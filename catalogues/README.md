# Provisional consumer catalogues

This project is independent of CP/M Image Workbench. cpmtools, LibDsk and other
projects can consume its references and exports without a Workbench dependency.
The permanent historical identities remain in `formats/NNNN.yaml`.

## cpmtools

`cpmtools/diskdefs` is a redistributable **148-entry upstream subset**: 147
cpmtools 2.24 entries and `vt180` restored from the older pinned snapshot.
It is not the complete 341-entry consolidated research baseline, which is held
privately pending source-rights review. The subset is GPL-3.0-or-later; see
`../sources/cpmtools/2.24/COPYING` and the accompanying upstream README.

Place a copy named `diskdefs` in the working directory used by cpmtools, then
use a canonical identifier, for example `cpmls -f ibm-3740 disk.img`.
Preserve your existing diskdefs before installing. Original upstream extensions
and existing `libdsk:format` directives are retained, not newly validated mappings.
The subset is provisional; its presence does not certify a historical image or
physical format. cpmtools logical sectors/skew are not necessarily physical
sectors/interleave. Container headers, side traversal and mixed boot tracks
still need format-specific evidence.

Rebuild with `python scripts/build_cpmtools_catalogue.py`; verify with
`python scripts/check_catalogues.py`. No private input is required.
The export documents the missing `trsi` terminator repair, restoring the older
`vt180` entry, and normalizing eighteen inline-comment headers so cpmtools can
find their canonical names. Each entire original inline header is retained in
an adjacent comment. No numerical directive is changed. The runtime smoke check
opens 147 of 148 entries; upstream `td143ssdd8` rejects its extent size and needs
review before use. See `../docs/cpmtools-runtime-check.json`.

## LibDsk

The unchanged 1.5.22 references are in `../sources/libdsk/1.5.22/`.
`dsksgeom.c:stdg[]` is authoritative for built-ins: 36 rows, 35 distinct names.
The 25-section `libdskrc.sample` is an incomplete example, not a catalogue.
The source table includes non-CP/M formats and two conflicting `c64cpm` rows.
`libdsk/builtins.json` preserves all 36 source rows with their original names
and row numbers. `libdsk/libdskrc.reference` exports 34 unambiguous named
sections in LibDsk configuration syntax; both conflicting `c64cpm` variants
remain commented research blocks. These are LGPL-2.0-or-later derivatives of
the source table, including its non-CP/M entries. They do not add new cpmtools
mappings. Rebuild with `python scripts/build_libdsk_reference.py`.
Review the reference configuration before copying sections into a LibDsk
configuration: it is a transcription of source defaults, not a validated custom
physical catalogue. Configuration loading has not been runtime tested.
Do not load a generated geometry merely because capacities match. A reviewed
custom `libdskrc` catalogue is a roadmap deliverable; none is represented here
as historically validated.

## Working baseline and publication gate

The supplied `diskdefs-consolidated-formatted` is the provisional 341-entry
working baseline. The 229 disabled candidates remain research, not active
directives. Their source hashes and independent counts are public in
`../sources/research-package-audit.json`; their text remains private.
See `../docs/research-integration.md` for exclusions, ambiguities and next steps.

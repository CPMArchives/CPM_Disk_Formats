# Source references and provenance

The repository is the application-independent research home for CP/M disk
formats. Upstream definitions are evidence, not complete historical
specifications. Retain original identifiers, comments and conflicting variants;
never infer physical identity solely from logical parameters or capacity.

## Current inventory

The user-assembled 20-file package was inspected on 2026-12-04. Its original
acquisition dates are unknown. Exact sizes/SHA-256 and per-file publication
status are in [research-package-inventory.json](research-package-inventory.json).
Independent counts and structural findings are in
[research-package-audit.json](research-package-audit.json). All admitted package
files are byte-for-byte copies, including original line endings.

## cpmtools

- Original pinned snapshot: `cpmtools-diskdefs-e534e20.txt`, unchanged.
- Repository: https://github.com/lipro-cpm4l/cpmtools
- Original branch: `cpm4l/cpmtools-2.21`; commit
  `e534e20c15973a9559e981efb498a102020e5db7`.
- Original blob SHA: `68cb8f111733674310654a3f19adbdfce9f8fdaa`;
  131 named entries, 130 active terminators (`trsi` has `#end`).
- Supplied `diskdefs.cpmtools` is identical to that pinned snapshot.
- `cpmtools/2.24/diskdefs`: 147 named entries; exact match to the freshly
  retrieved 2.24 archive's diskdefs. The same `trsi` issue is retained unchanged
  in the reference, and repaired explicitly only in the consumer export.
- `cpmtools/2.24/diskdefs.5.in`: exact upstream template match;
  `diskdefs.5`: supplied configured manual (date November 4, 2026).
- Upstream archive: https://www.moria.de/~michael/cpmtools/files/cpmtools-2.24.tar.gz .
  Repacked releases can differ; use the inventory's exact archive/file hashes.
- Licence: GPL-3.0-or-later, per upstream README; unchanged README and COPYING
  accompany the references. The older pinned README grants the same terms:
  https://github.com/lipro-cpm4l/cpmtools/blob/e534e20c15973a9559e981efb498a102020e5db7/README .

Do not treat logical `seclen`, `sectrk`, `skew` or `skewtab` as independently
established physical recording/interleave. Existing source extensions remain
subject to backend-specific interpretation. The public 148-entry export and
its compatibility repairs are described in [consumer catalogues](../catalogues/README.md).

## LibDsk 1.5.22

- Upstream archive: https://www.seasip.info/Unix/LibDsk/libdsk-1.5.22.tar.gz .
- All six supplied references exactly match this archive, byte-for-byte.
- `libdsk/1.5.22/dsksgeom.c` ← `lib/dsksgeom.c` (authoritative `stdg[]`).
- `libdsk/1.5.22/libdsk.h` ← `include/libdsk.h` (declares version 1.5.22).
- `libdsk/1.5.22/libdskrc.sample` ← `doc/libdskrc.sample` (incomplete example).
- `libdsk/1.5.22/libdskrc.5` ← `man/libdskrc.5` (its older displayed manual
  version/date do not change the containing release's identity).
- `libdsk/1.5.22/libdsk.txt` ← `doc/libdsk.txt`.
- `libdsk/1.5.22/ChangeLog` ← `ChangeLog` (release entry 2025-08-09).
- Unchanged `doc/COPYING` accompanies these references; source headers specify
  GNU Library GPL v2 or later (LGPL-2.0-or-later). Retain John Elliott's and
  other contributors' original notices; do not relicense the copies as MIT.

Independent enumeration confirms 36 table rows, 35 distinct names, and 25 sample
sections. Two `c64cpm` rows differ; do not collapse or silently choose one.
Not all listed geometries are CP/M historical formats. The source-level
`dg_store` OUTOUT/OUTBACK reversal is recorded in the integration report; it is
not runtime verified. Custom physical geometries and verified mappings remain
roadmap work, not inferred active directives.
The machine-readable built-in index and configuration-syntax reference in
`../catalogues/libdsk/` are marked LGPL-2.0-or-later source transcriptions;
they preserve all rows and disable the conflicting duplicate name. They do not
claim runtime configuration validation or create cross-source equivalences.

## Private commercial/derived references

The original `cpmdisks.def` (85,231 bytes) and `DISKS.FDF` (51,948 bytes), all
five converted/consolidated/report files, and three historical/web indexes are
excluded from this public repository. Their hashes identify the evidence
without redistributing its contents. See [redistribution review](../docs/redistribution-review.md)
and [integration report](../docs/research-integration.md) for exact exclusions.

The retrieved 22DISK evaluation archive is a separate 187-record edition from
the supplied 483-record corpus. Preserve both identities; do not attribute the
larger corpus to that download without further evidence. Supplied `DISKS.FDF`
matches BetterCPM's translated `metadata/DISK.FDF`, not the original external
binary. Existing public availability does not establish publication permission.

## Historical Maslin index leads

The supplied `sysdiskd-1995` and `sysdiskd-1997` are distinct historical catalogue
captures, retained privately with their checksums. Their date labels are supplied
labels, not independently authenticated creation dates. The modern
`maslin-index.html` identifies HUMONGOUS Archives; it is a discovery page rather
than an original historical format catalogue. Exact capture URL/date and
redistribution terms are outstanding.

Useful public source leads:

- https://gaby.de/sysdisk.htm — describes the recovered 1995–1997 tape backups;
  does not authenticate each supplied file or grant rights in referenced software.
- https://cpmarchives.classiccmp.org/cpm/Software/maslin/index_dirHTML.html —
  collection inventory, including historical index filenames and sizes.
- https://classiccmp.org/cpmarchives/cpm/Software/maslin/ — archive link present
  in the supplied modern HTML; verify individual image provenance before use.

An index's SSSD/DSDD label or system association is a research lead, not enough
information for a physical geometry or a historical-validation claim. Keep
original image checksums/acquisition evidence separate from derived content.

# Research package integration — 2026-12-04

## Repository and branch inspection

Integration starts at `main` commit `f48ec7ec056604274ff862642b3aac4859e1e500`.
All 136 permanent YAML records, the schema, previous imports and Kaypro physical
geometry evidence are preserved. PRs #1–#9 are closed and merged; no open PR was
present at inspection. The original 131-entry snapshot remains unchanged.

Two older branches remain untouched. `montezuma-cross-reference` contains one
unmerged screening report (`570bab3`), with 43 parameter-compatible candidates
out of 112 source records and no confirmed physical equivalences. Its report
must still be reconciled against current records rather than blindly merged.
`pilot-formats-round2` contains two provenance edits relative to its merge base;
its LibDsk 1.5.22 assertions require reconciliation with the current `main`
records. The freshly verified reference files now provide the evidence for a
future focused update. Neither branch is overwritten or reset.

## Independently verified package counts

The user-assembled `temp.zip` contains exactly the expected 20 files.
`sources/research-package-inventory.json` records byte sizes, SHA-256 checksums,
publication decisions, upstream verification downloads and private working hashes.
`sources/research-package-audit.json` is reproducible using
`python scripts/audit_research_package.py /private/path/to/temp`.

| Input | Independent result |
|---|---|
| `diskdefs-2.24` | 147 unique active headers; 146 active terminators; `trsi` lacks `end` |
| `diskdefs.cpmtools` | 131 unique active headers; 130 active terminators; same `trsi` issue |
| `diskdefs.22disk` | 254 active + 229 commented candidates = 483 |
| `diskdefs-consolidated` | 341 unique active entries, all terminated |
| `diskdefs-consolidated-formatted` | 341 unique active entries; same active directive sequences as unformatted version |
| `diskdefs-research` | 229 commented candidates; no active definitions |
| indexed `cpmdisks.def` | 483 records, 483 unique ordered offsets, 482 source IDs; `SPE2` occurs twice |
| LibDsk `stdg[]` / sample | 36 table rows, 35 distinct names / 25 sample sections |

The merge report's arithmetic is consistent: 147 current + 1 restored (`vt180`)
+ 193 added canonical entries = 341. The 254 active converted entries divide into
193 added entries and 61 alias mappings (31 to upstream, 30 within converted
entries). The merge decisions themselves are provisional; this accounting does
not establish historical identity. Duplicate `SPE2` records retain separate
`22disk-spe2-1` and `22disk-spe2-2` candidate identifiers in private research.

## Working baseline and public subset

The supplied formatted consolidated database is the **provisional working
baseline**, not an accepted historical catalogue. All its active numerical
parameters match the unformatted consolidated file. All 147 current upstream
active directive sequences are also retained unchanged in that baseline.

A private working copy reduces repeated source/verification/default assumptions
and identical metadata within an entry, preserves comments, aliases, machine
associations and physical variants, and moves 254 record-index/offset lines into
the private merge report. Its 341 directive sequences remain unchanged. The
original 20 files remain intact, including the 229 disabled research entries.
The original merge report is retained privately as historical evidence; its
claims of equivalence or runtime availability are not adopted without checking.

The public `catalogues/cpmtools/diskdefs` contains the clearly labeled 148-entry
upstream subset. It restores `vt180` and repairs only the missing active `trsi`
terminator; it does not change numerical directives. Original freeform/parameter
comments remain. Eighteen upstream headers contain inline comments preceded by
whitespace which cpmtools 2.24 retains in the parsed format name; the exporter
normalizes those executable headers and preserves each entire original header
in an adjacent `# Original header:` comment. This explicit compatibility repair
keeps canonical names usable without discarding source commentary. Unchanged
upstream references remain available for exact comparison.

The public subset is not a substitute for publishing the 341-entry baseline:
that step remains blocked by the source-rights review described below. No new
LibDsk mapping, geometry-based alias or permanent YAML record is introduced.

`catalogues/libdsk/builtins.json` also preserves all 36 built-in source rows,
and `libdskrc.reference` renders 34 unambiguous names in configuration syntax.
Both conflicting `c64cpm` rows remain disabled comments. These are marked LGPL
reference transcriptions, including non-CP/M geometries, not newly established
historical matches. The literal source recording-mode value `1` is rendered as
`FM` using `libdsk.h`'s `RECMODE_FM = 0x0001`; original values remain in JSON.
The source enum names map directly to parser strings rather than going through
the apparently reversed `dg_store` serializer. Configuration loading remains
runtime unverified; the reversal itself is still only a source observation.

## Source identity, licences and exclusions

Ten package files are admitted unchanged: the two cpmtools snapshots, two
cpmtools manual files, and six LibDsk references. All eight package files with
direct upstream counterparts in the downloaded 2.24/1.5.22 archives match
byte-for-byte; the configured `diskdefs.5` is retained as a generated manual.
The older snapshot matches the repository's pinned 2.21 source byte-for-byte.
Upstream COPYING files and the cpmtools licensing README accompany them.
See `sources/README.md` and `docs/redistribution-review.md`.

The following ten package files are excluded from the public commit:

- `cpmdisks.def`, `DISKS.FDF`: no authorization to publish these supplied originals.
- `diskdefs.22disk`, `diskdefs-consolidated`, `diskdefs-consolidated-formatted`,
  `diskdefs-research`, `diskdefs-merge-report.txt`: conversion/consolidation
  retains commercial source descriptions and compilation choices, or derived
  catalogue mappings; publication rights remain unresolved.
- `maslin-index.html`, `sysdiskd-1995`, `sysdiskd-1997`: exact acquisition provenance
  and redistribution terms are unresolved; preserve privately and publish links,
  identity/checksum evidence and a research task instead of assuming permission.

`DISKS.FDF` is 51,948 bytes and matches the locally available BetterCPM
`metadata/DISK.FDF` SHA-256 `adc8fe74ec0435482b574648ec476b366a1f2b826fca28a2a3f439c6d8c9573e`.
It is the translated text catalogue, not the 10,752-byte original external
Montezuma binary. Translation or another project's inclusion decision does not
supply a new redistribution grant; it stays private here as requested.

A newly retrieved 22DISK 1.44 evaluation archive has a **different** 35,367-byte,
187-record `CPMDISKS.DEF`, SHA-256
`74ede4b6358c9ea2074140123b90bb994c4d67bb35dfbe4fa8e199f11f71e828`.
It does not establish the provenance or registration status of the supplied
85,231-byte, 483-record corpus. Both identify version 1.44; that is not enough
to call them the same edition. The evaluation distribution notice requires an
unaltered, complete distribution; it is not a licence for this conversion.
No rightsholder has been contacted and no permission has been inferred.

## Ambiguities retained

- **Bondwell 12:** private `BON1` description says 256 × 10 while encoded fields
  specify 18 sectors; it gives 128 directory entries versus upstream `bw12`'s
  64. Preserve both and verify authentic images/BIOS; do not change fields to
  agree with the label or declare a geometry-only equivalent.
- **Kaypro:** `kpii` has an explicit `dirblks 4` in the latest source, absent from
  older parameters. `KAY2`/`KAY3` remain separate candidates against `kpiv`.
  Current YAML evidence distinguishes side-0 IDs 0–9 and side-1 IDs 10–19;
  logical skew 0 does not mean physical interleave 0. Preserve the existing
  FlashFloppy-source qualifications and separate media evidence from emulator
  image ordering. Recheck allocation masks, side-specific IDs and traversal.
- **Montezuma:** the older branch discusses 112 source records versus 107
  admitted translated records and five excluded external records (`MMF003`,
  `MMF031`, `MMF064`, `MMF071`, `MMF087`). Existing provisional YAML records stay
  intact; their status and source evidence are not upgraded by this package.
- **LibDsk:** duplicate `c64cpm` rows differ in cylinder count and gap values;
  the sample omits built-ins. `dg_store` writes OUTOUT as `outback` and OUTBACK
  as `outout`, while the parser maps those strings literally. This is a
  source-level observation, **not runtime verified**, and no workaround is added.
- The inherited `myz80` mapping and upstream extensions such as `sides`,
  `datarate`, `fm`, offset units and logical extents still require backend-specific
  review. Logical-sector equality does not establish physical recording.

## Validation and practical limits

The existing YAML/schema validator and negative tests pass for all 136 unchanged
records. `scripts/check_catalogues.py` verifies admitted hashes, reproducible
export, unique/terminated identifiers and exact upstream directive preservation.
CI now runs this check as well.

A freshly built POSIX-only cpmtools 2.24 opens synthetic sparse images for
**147 of 148** public entries. `td143ssdd8` fails with `extent size less than
16384`; retain its upstream fields and flag the failure. No historical image,
file roundtrip, hardware access, LibDsk backend or serialized side-order behavior
is validated by this smoke check. Full per-entry results and a reproducible
runner are in `docs/cpmtools-runtime-check.json` and
`scripts/smoke_cpmtools_catalogue.py`. Passing opens do not establish that all
source extensions are interpreted, that sectors are mapped correctly, or that
a cpmtools geometry represents the physical medium.

Authentic historical validation and a reviewed custom LibDsk catalogue remain
explicit roadmap work. Record provenance/checksums, directory/file evidence,
sector IDs and side traversal before promoting any candidate.

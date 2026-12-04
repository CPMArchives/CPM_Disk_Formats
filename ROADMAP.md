# Roadmap / Deferred Work

This document tracks future work without committing to a particular schema or implementation.

## Expanded disk-format research programme — 2026-12-04

1. Resolve publication rights for the 483-record 22DISK corpus and its converted
   descriptions/compilation. Retain the 341-entry formatted consolidated baseline
   and 229 disabled candidates privately until the review is complete. Investigate
   edition/registration provenance; the retrieved evaluation archive has 187 records.
2. Audit every inherited alias merge against full DPB/allocation fields, sector
   IDs on each side, side order, head IDs, recording mode, boot areas and source
   identity. Keep disagreements as variants and uncertain candidates disabled.
   Do not promote normalized parameter or geometry-only matches to directives.
3. Cross-reference built-in LibDsk geometries against `sources/libdsk/1.5.22/dsksgeom.c`
   (`stdg[]`), not just the incomplete sample. Resolve duplicate `c64cpm` rows;
   distinguish non-CP/M geometries and logical versus physical parameters.
4. Develop a reviewed custom `libdskrc` physical-geometry catalogue where built-ins
   do not suffice. Verify sector-ID bases/sequences and side traversal, including
   differing per-side numbering. Test configuration parsing and physical/logical
   mapping before adding any `libdsk:format` directives.
5. Investigate the source-level `dg_store` OUTOUT/OUTBACK serialization reversal
   against parser behavior. It is observed in the 1.5.22 source, **not runtime
   verified**. Do not silently swap catalogue settings as a workaround.
6. Revisit unsupported side traversal, reversed heads, complemented bytes, mixed
   track/boot geometries, SOFS units, unknown tokens and allocation mismatches.
   State raw-image byte-order assumptions separately from physical interleave.
7. Validate against authentic historical images: preserve original acquisition
   provenance, unmodified checksums, container identity and extraction methods;
   record directory/file checksums, sector observations and independent evidence
   using the existing validation protocol. Synthetic tests are not historical proof.
8. Prioritize Bondwell 12 description/sector-count and directory-size conflicts,
   Kaypro II/IV allocation and per-side sector IDs, and the Montezuma 107/112
   record distinction/five excluded external records. Preserve all competing
   evidence; do not inherit another project's inclusion decision as permission.
9. Reconcile reviewed evidence into permanent YAML records, then build consumer
   exports and SQLite without making Workbench a dependency. Preserve source IDs,
   aliases, searchable machine associations, comments and per-source licences.
10. Resolve the existing `td143ssdd8` extent-size runtime rejection without silently
    changing the upstream technical values. Verify remaining source extensions
    (`sides`, `datarate`, `fm`) and existing LibDsk mappings with the intended backend.

See [integration evidence and limitations](docs/research-integration.md).

## Manufacturer-supported floppy hardware catalogue

**Status:** Deferred — research and design not started.

Investigate how the CP/M Disk Formats Database should record **manufacturer-official floppy hardware configurations** and associate them with historical disk formats. Scope includes factory-shipped equipment and manufacturer-supported drives, controllers, and upgrades; aftermarket and homebrew configurations are out of scope for this catalogue.

The catalogue could span dozens of manufacturers and over a hundred configurations. Treat it as a substantial historical research and verification project, not a small metadata addition.

Before changing the schema:

- Review existing historical-identity, compatibility, and provenance fields to avoid duplicating information.
- Determine how to represent manufacturers, computer models, official hardware configurations, physical disk formats, and the potentially many-to-many relationships among them.
- Require documentary provenance for each hardware association; do not infer a unique drive or controller from a disk definition or capacity alone.
- Preserve the database's application-independent role and its YAML-authoritative / generated-SQLite architecture.

**Potential consumer:** CP/M Image Workbench, for selecting or deriving physical parameters when creating/recreating IMD images and for assessing compatibility with historically supported hardware. Distinguish the intended target hardware from the imaging hardware used to reproduce a disk.

**Deliverable when resumed:** A reviewed data-model proposal and a small source-backed pilot covering a few manufacturer-supported configurations. No schema change, bulk research, or Workbench implementation is authorized by this TODO.

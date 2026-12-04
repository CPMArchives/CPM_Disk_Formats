# CP/M Disk Formats Database

An open, application-independent reference of historical CP/M disk formats.

## Scope

The database records physical media and recording characteristics, logical organization, CP/M filesystem parameters, system/boot areas, compatibility, historical identity, and provenance. Disk-image container formats and individual disk damage are outside its primary scope.

## Storage

- `formats/NNNN.yaml`: authoritative YAML 1.2 records, one per permanent numeric ID.
- `schema/format.schema.json`: initial record schema (Draft 2020-12).
- SQLite will be generated from YAML, not edited independently.
- Format ID 0001 is reserved for IBM 3740.
- Missing technical information is permitted; do not invent values.
- Relationships are reciprocal and validated at catalogue level.

## Status

Schema v0.1 and 136 provisional YAML records are on `main`; this is not yet a
complete or historically verified catalogue. Existing record IDs and physical
evidence are preserved alongside the expanded research programme.

## Consumer catalogues and research

This repository is the application-independent home for CP/M disk-format
research; CP/M Image Workbench is one possible consumer. cpmtools and LibDsk
references and catalogues are intended for reuse by other projects.

- [Consumer catalogues](catalogues/README.md): a reproducible 148-entry cpmtools
  upstream subset, with original numerical directives retained.
- [Source references and licences](sources/README.md): unchanged admitted
  references, source versions, checksums, and explicit private exclusions.
- [Research integration report](docs/research-integration.md): independent
  package counts, provisional 341-entry working baseline, conflicts and blockers.
- [Editing conventions](docs/catalogue-editing.md) and [roadmap](ROADMAP.md).

The full consolidated baseline and disabled research candidates remain private
pending redistribution review; the public subset is clearly distinguished from
them. Third-party references and derived exports retain their upstream licences;
the repository's MIT licence does not relicense those files.

## Sources

Initial sources: cpmtools `diskdefs` and LibDsk 1.5.22 built-in geometry table. Source definitions are evidence, not necessarily complete historical specifications.

See `docs/schema-notes.md` and `sources/README.md`.

## Historical validation

Format records may optionally include an evidence-based `validation` section, independent of their lifecycle `status`. See [validation protocol](docs/validation.md). No existing record is automatically marked validated by this schema change.

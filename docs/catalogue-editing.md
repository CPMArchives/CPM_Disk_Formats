# Catalogue editing conventions

Preserve canonical upstream identifiers and existing CLI compatibility. Put
alternate source identifiers in `# Aliases:` comments, and searchable historical
system associations in `# Machines:` comments. Comments do not define executable
aliases; consumers need to use the canonical `diskdef` name. Associations require
evidence and must be marked provisional when uncertain.

Use the supplied formatted baseline's heading convention: a `# ` line followed
by as many dashes as characters in `diskdef NAME`, then `diskdef NAME`, then the
same separator. Keep original freeform comments and inline comments, including
spelling and historical annotations. Add entry-specific metadata in a separate
`# --------` block; omit an empty block. Follow it with a blank line, parameters
indented by two spaces, and an unindented `end`. Preserve comments attached to
parameters. Do not change technical values to make them look consistent.

The cpmtools exporter normalizes inline-comment headers because cpmtools 2.24
retains whitespace before the comment in the parsed identifier. Preserve each
whole original header in an adjacent `# Original header:` comment; do not silently
discard the comment or rename the canonical identifier.

State common source/version/licence, raw-image assumptions and unverified
status once in the catalogue header/README. Keep exceptions beside the affected
entry. Avoid repeating identical geometry/DPB details for every alias. Put binary
record indexes/offsets in the merge report rather than each working stanza;
retain the source ID and checksum so the evidence remains traceable.

Do not merge identities on geometry or normalized filesystem equality alone.
Preserve unique physical distinctions, conflicting parameters and alternative
layouts as variants. Keep unsupported side traversal, complement, mixed-track
and unexplained allocation cases disabled until independently resolved. Document
every parser repair separately from formatting. Never uncomment research entries
or add `libdsk:format` directives on a geometry-only match.

The private baseline's current alias merges are inherited hypotheses, not newly
certified equivalences. Review each merge against sector IDs on every side,
side order, complete DPB/allocation semantics and authentic image evidence before
promoting it into the permanent YAML identity catalogue.

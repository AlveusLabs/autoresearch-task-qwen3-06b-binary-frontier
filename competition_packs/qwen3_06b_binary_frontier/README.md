# Qwen3 1.7B Mostly-Binary Compression Frontier

This validator-owned pack measures hidden heldout PPL against true compression.
The `qwen3_06b` pack path and `qwen3-06b-*` public slug are compatibility
handles; the active model contract is Qwen3 1.7B.

The included starter trains a deterministic layerwise output-matching proxy:
each layer may emit `binary_basis_scales` so the fixed validator can replay the
same additive binary bases and high-precision rescue mask.

Primary submission surface:

- `artifact_uri` pointing at a compressed artifact in a public Hugging Face repo
  or another public HTTPS location
- `artifact_sha256` and `artifact_size_bytes` for the exact bytes validators
  must download

Recipe/code patches are optional metadata; coordinators store only URI/integrity
metadata.
Validators download, load, account for, and score the artifact directly.

Artifact accounting is validator-computed. The hard checks are:

- parameter count within the Qwen3 1.7B binary-compatible cap
- compressed representation size within a 90% binary plus 10% 16-bit rescue budget
- non-binary rescue fraction at or below `10%`

Miners can use additive binary bases, residuals, side tables, or other designs
as long as every extra component is declared in `artifact.accounting.extra_entries`
or a layer `extra_components` list so the validator counts the parameters, bits,
and rescue usage.

What stays fixed:

- the benchmark harness
- the hidden shard selection contract
- the layer manifest and inference contract
- the hard eligibility filters
- the `0.02`-nat PPL resolution used before accepting a new PPL best

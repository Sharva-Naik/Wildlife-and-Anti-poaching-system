# Conversion record: terai-nepal

This package retains the supplied runtime bytes under the recorded upstream terms. Sparrow did not train or reconvert those bytes in this remediation.

- Model ID: `terai-nepal`
- Model title: terai-nepal
- Creator/developer: Alexander Merdian-Tarko / TeraiNet
- Rights holder (recorded): Alexander Merdian-Tarko / TeraiNet
- Rights status: `verified`
- Rights record: `model-zoo-rights-adjudication-v1#46`
- Final hosting status: `hosted`
- Catalog hosting status: `hosted`
- Original source: https://github.com/alexvmt/TeraiNet
- Terms evidence source: https://github.com/alexvmt/TeraiNet
- Catalog weight terms: `MIT`
- Framework terms (separate from weight authority): none recorded
- Commercial use: `true`; status `allowed`
- Restrictions (recorded): attribution
- Conversion permission: `verified`
- Source version (catalog): unavailable in the frozen catalog
- Required attribution/reference (catalog): Alexander Merdian-Tarko. TeraiNet (Terai Nepal classifier). Hugging Face model repository: https://huggingface.co/alexvmt/TeraiNet; project details: https://github.com/alexvmt/TeraiNet

Frozen audit records (historical evidence, not a new grant or conversion run):

- Recorded weight terms: MIT
- Terms/conflicts: 

This generator changes packaging/compliance text only; it performs no model conversion.

Frozen audit conversion assessment (not a reproduced recipe):

The shipped artifact is a straight format export (source checkpoint to ONNX/TFLite with no graph semantics change). CC 4.0 s2(a)(4) provides that changing format never produces Adapted Material, so ShareAlike and NoDerivatives very likely do not attach. Under an OSI grant modification is permitted outright.

## Recorded tool, version, graph and precision details

```json
{}
```

Unrecorded quantization, embedded non-maximum suppression, removed heads, source-checkpoint hashes and converter identity are not inferred from filenames.

## Explicit unknowns

- `catalog.version`: Unavailable in the frozen catalog.
- `conversion.command`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.
- `conversion.converter`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.
- `conversion.graph_nms`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.
- `conversion.quantization`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.
- `conversion.removed_heads`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.
- `conversion.tool`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.
- `conversion.tool_version`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.
- `frozen_evidence.evidence_gaps_r3`: None on the rights layer. The only open item is Sparrow's own packaging repair, which is an action, not a gap.
- `original_copyright_notice`: A complete model-specific original licence/copyright notice was not supplied. Catalog attribution is reproduced without inventing a copyright year or grant.
- `source_artifact.acquisition_date`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.
- `source_artifact.file`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.
- `source_artifact.revision`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.
- `source_artifact.sha256`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.
- `source_artifact.url`: Unavailable in the supplied structured provenance; no checkpoint identity or conversion detail has been inferred.

## Retained runtime-resource SHA-256s

| Retained resource | Bytes | SHA-256 |
| --- | ---: | --- |
| `1/model.onnx` | 211599701 | `be03ad50c26178c7ed7c23ece72fb58e3ad9ad3a7c7ebcbb8369db27d85765d5` |
| `labels.txt` | 105 | `a0b768a26e2f0a00e08b7d85b7c3da8a6d4d2baca1a5ee0948a465a2056f4c2d` |
| `manifest.toml` | 1373 | `a3abf3d93cf08e940fca90bad15c70f7fbcf85045f3b99f0dbb6c24d8f5eeb26` |

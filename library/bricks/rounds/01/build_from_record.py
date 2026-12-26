"""Build round 1 of the Bricks study from its source record.

The source is DeepSeek's conversation 014-13 (the project's record
014-13-00-DPSK-Attention.txt, 7,511 lines). The record itself stays private;
this script takes from it only DeepSeek's own method paper, plan, Brick files
and handoff, by line number, and writes them unchanged.

Rules, the same every time:
1. The record must have the SHA-256 below, or the script stops.
2. Each file is a run of whole record lines (first and last line given,
   counted from 1), written as they are with a newline after each line.
3. Nothing else from the record is used: not Jason's messages, not the
   discussion before line 878 (lines 1-877: a discussion of a paper on
   consciousness that is not the project's, then the conversation on
   Transformers, typed attention, control gating and Brick programming that
   led to the method paper; it holds Jason's messages), not DeepSeek's
   remarks between files.
4. The record marks a file by a label line and a code fence. Two helper files
   were introduced under a shared label (record lines 3352 and 4448), so their
   ranges were set by hand to the lines between the fences. Every other range
   was found by tools/extract.py (in review/tools), and matches it.
5. Line 3751, in Brick 2, asks for empty __init__.py files in each test
   subdirectory, and lines 3352 and 4448 name tests/__init__.py for Bricks 2
   and 3. The other Bricks' tests import tests._helpers the same way, but the
   record gives no __init__.py for them. The script creates all 29, empty:
   7 asked for, 22 by the same convention.

Usage: python3 -B build_from_record.py <record.txt> <output folder>
"""
import hashlib
import sys
from pathlib import Path

RECORD_SHA256 = "b069dc255bff908014becd47cae8847934acaacfbd3019baed0b2f90778ece76"

# (path under the output folder, first line, last line)
DOCUMENTS = [
    ("method/brick-spec-v0.1.md", 878, 1411),
    ("rounds/01/plan.md", 1417, 1717),
    ("rounds/01/handoff.md", 7384, 7505),
]

# (path under rounds/01/bricks/, first line, last line)
BRICK_FILES = [
    ('tokens/brick.yaml', 1732, 1796),
    ('tokens/CONTRACT.md', 1804, 1882),
    ('tokens/README.md', 1890, 1971),
    ('tokens/FAILURES.md', 1979, 2045),
    ('tokens/pyproject.toml', 2053, 2069),
    ('tokens/src/tokens/__init__.py', 2079, 2088),
    ('tokens/src/tokens/token_kind.py', 2094, 2106),
    ('tokens/src/tokens/token.py', 2112, 2169),
    ('tokens/src/tokens/vocab.py', 2175, 2215),
    ('tokens/src/tokens/tokenizer.py', 2221, 2249),
    ('tokens/tests/__init__.py', 2259, 2259),
    ('tokens/tests/_helpers.py', 2265, 2303),
    ('tokens/tests/unit/test_token.py', 2309, 2391),
    ('tokens/tests/unit/test_vocab.py', 2397, 2461),
    ('tokens/tests/unit/test_tokenizer.py', 2467, 2516),
    ('tokens/tests/contract/test_roundtrip.py', 2522, 2564),
    ('tokens/tests/contract/test_errors.py', 2570, 2607),
    ('tokens/tests/contract/test_contains.py', 2613, 2649),
    ('tokens/tests/property/test_roundtrip_property.py', 2655, 2700),
    ('tokens/tests/property/test_bijection.py', 2706, 2750),
    ('tokens/tests/composition/test_with_mock_embeddings.py', 2756, 2831),
    ('tokens/tests/claims/test_no_claims.py', 2837, 2849),
    ('embeddings/brick.yaml', 2912, 2972),
    ('embeddings/CONTRACT.md', 2980, 3026),
    ('embeddings/README.md', 3034, 3120),
    ('embeddings/FAILURES.md', 3128, 3168),
    ('embeddings/pyproject.toml', 3176, 3194),
    ('embeddings/src/embeddings/__init__.py', 3204, 3214),
    ('embeddings/src/embeddings/token_embedding.py', 3220, 3239),
    ('embeddings/src/embeddings/positional.py', 3245, 3299),
    ('embeddings/src/embeddings/embedding.py', 3305, 3345),
    ('embeddings/tests/unit/test_embedding.py', 3371, 3450),
    ('embeddings/tests/unit/test_positional.py', 3456, 3510),
    ('embeddings/tests/contract/test_batch_independence.py', 3516, 3560),
    ('embeddings/tests/property/test_invariants.py', 3566, 3603),
    ('embeddings/tests/claims/test_positional_injectivity.py', 3609, 3656),
    ('embeddings/tests/composition/test_with_tokens.py', 3662, 3746),
    ('typed_attention/brick.yaml', 3809, 3880),
    ('typed_attention/CONTRACT.md', 3888, 3953),
    ('typed_attention/README.md', 3961, 4117),
    ('typed_attention/FAILURES.md', 4125, 4167),
    ('typed_attention/pyproject.toml', 4175, 4193),
    ('typed_attention/src/typed_attention/__init__.py', 4203, 4216),
    ('typed_attention/src/typed_attention/schema.py', 4222, 4292),
    ('typed_attention/src/typed_attention/mask.py', 4298, 4362),
    ('typed_attention/src/typed_attention/attention.py', 4368, 4441),
    ('typed_attention/tests/unit/test_mask_builder.py', 4471, 4591),
    ('typed_attention/tests/unit/test_schema_and_registry.py', 4597, 4663),
    ('typed_attention/tests/unit/test_attention_module.py', 4669, 4736),
    ('typed_attention/tests/contract/test_firewall_weights.py', 4742, 4802),
    ('typed_attention/tests/property/test_determinism_and_mask.py', 4808, 4875),
    ('typed_attention/tests/composition/test_with_embeddings.py', 4881, 4921),
    ('typed_attention/tests/claims/test_firewall.py', 4927, 5047),
    ('control_gate/brick.yaml', 5106, 5171),
    ('control_gate/CONTRACT.md', 5179, 5243),
    ('control_gate/README.md', 5251, 5378),
    ('control_gate/FAILURES.md', 5386, 5425),
    ('control_gate/pyproject.toml', 5433, 5452),
    ('control_gate/src/control_gate/__init__.py', 5462, 5466),
    ('control_gate/src/control_gate/control_state.py', 5472, 5500),
    ('control_gate/src/control_gate/gate.py', 5506, 5610),
    ('control_gate/tests/_helpers.py', 5620, 5638),
    ('control_gate/tests/unit/test_extract_control_state.py', 5644, 5698),
    ('control_gate/tests/unit/test_gate_module.py', 5704, 5798),
    ('control_gate/tests/contract/test_determinism_and_tiebreak.py', 5804, 5838),
    ('control_gate/tests/property/test_structural.py', 5844, 5874),
    ('control_gate/tests/composition/test_with_typed_attention.py', 5880, 5910),
    ('control_gate/tests/claims/test_pipeline_invariance.py', 5916, 6051),
    ('experiment/brick.yaml', 6110, 6186),
    ('experiment/CONTRACT.md', 6194, 6249),
    ('experiment/README.md', 6257, 6387),
    ('experiment/FAILURES.md', 6395, 6463),
    ('experiment/pyproject.toml', 6471, 6495),
    ('experiment/src/experiment/__init__.py', 6505, 6516),
    ('experiment/src/experiment/data.py', 6522, 6632),
    ('experiment/src/experiment/models.py', 6638, 6744),
    ('experiment/src/experiment/trainer.py', 6750, 6862),
    ('experiment/src/experiment/report.py', 6868, 6916),
    ('experiment/src/experiment/runner.py', 6922, 6981),
    ('experiment/tests/_helpers.py', 6991, 6997),
    ('experiment/tests/unit/test_data.py', 7003, 7072),
    ('experiment/tests/unit/test_models.py', 7078, 7118),
    ('experiment/tests/contract/test_model_difference.py', 7124, 7155),
    ('experiment/tests/property/test_reproducibility.py', 7161, 7186),
    ('experiment/tests/composition/test_full_pipeline.py', 7192, 7225),
    ('experiment/tests/claims/test_c0.py', 7231, 7299),
    ('embeddings/tests/_helpers.py', 3355, 3365),
    ('typed_attention/tests/_helpers.py', 4451, 4465),
]

EMPTY_INIT_FILES = [
    'control_gate/tests/__init__.py',
    'control_gate/tests/claims/__init__.py',
    'control_gate/tests/composition/__init__.py',
    'control_gate/tests/contract/__init__.py',
    'control_gate/tests/property/__init__.py',
    'control_gate/tests/unit/__init__.py',
    'embeddings/tests/__init__.py',
    'embeddings/tests/claims/__init__.py',
    'embeddings/tests/composition/__init__.py',
    'embeddings/tests/contract/__init__.py',
    'embeddings/tests/property/__init__.py',
    'embeddings/tests/unit/__init__.py',
    'experiment/tests/__init__.py',
    'experiment/tests/claims/__init__.py',
    'experiment/tests/composition/__init__.py',
    'experiment/tests/contract/__init__.py',
    'experiment/tests/property/__init__.py',
    'experiment/tests/unit/__init__.py',
    'tokens/tests/claims/__init__.py',
    'tokens/tests/composition/__init__.py',
    'tokens/tests/contract/__init__.py',
    'tokens/tests/property/__init__.py',
    'tokens/tests/unit/__init__.py',
    'typed_attention/tests/__init__.py',
    'typed_attention/tests/claims/__init__.py',
    'typed_attention/tests/composition/__init__.py',
    'typed_attention/tests/contract/__init__.py',
    'typed_attention/tests/property/__init__.py',
    'typed_attention/tests/unit/__init__.py',
]


def main():
    record, out = Path(sys.argv[1]), Path(sys.argv[2])
    data = record.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != RECORD_SHA256:
        sys.exit(f"record SHA-256 is {digest}, expected {RECORD_SHA256}")
    lines = data.decode("utf-8").split("\n")
    written = 0
    for rel, first, last in DOCUMENTS + [("rounds/01/bricks/" + p, a, b) for p, a, b in BRICK_FILES]:
        path = out / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines[first - 1:last]) + "\n", encoding="utf-8", newline="\n")
        written += 1
    for rel in EMPTY_INIT_FILES:
        path = out / "rounds/01/bricks" / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"")
        written += 1
    print(f"wrote {written} files")


if __name__ == "__main__":
    main()

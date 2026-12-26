# Contract: experiment

The falsifiable-claim harness. Owns the synthetic task, the two model
variants, the trainer, the evaluator, and the report.

## Structural contract

### Types
- `Example(input_ids, kind, target, content_lang, ctrl_lang)` — frozen dataclass
- `TypedGatedModel(...)` — nn.Module with gate + lang_bias
- `UntypedModel(...)` — nn.Module without gate
- `ExperimentReport(...)` — frozen dataclass, JSON-serializable
- `run_experiment(seed, ...) -> ExperimentReport` — orchestrator

### Errors
- `ValueError` on invalid dataset params.
- `RuntimeError` if training produces NaN.
- `FileNotFoundError` on `ExperimentReport.load` for missing file.

### Immutability
- `Example` frozen.
- `ExperimentReport` frozen (save/load round-trip).
- Model parameters mutable (standard).

## Behavioral contract

### Preconditions
- `generate_dataset(n_examples, seed, matched_prob)` — `n_examples > 0`,
  `0 <= matched_prob <= 1`.
- `TypedGatedModel.forward(ids, kind)` — ids shape (B, T), kind length T.
- `UntypedModel.forward(ids)` — ids shape (B, T).

### Postconditions
- Dataset: every example's `target` is a content token (lang_id in {0,1}
  and content_id in {0,1,2,3}).
- Model forward: logits shape (B, T, V), dtype float32.
- `run_experiment` returns a report with 4 (input_lang, ctrl_lang) cells per
  model (typed_gated and untyped), each accuracy in [0, 1].

### Invariants

**Dataset integrity.** `target` token's `lang_id == ctrl_lang`.
`target` token's `content_id == (content_0's content_id + 1) % 4`.

**Model shapes.** Both models produce (B, T, V) logits.

**Report completeness.** Every report has entries for both models and all
4 cells, even if a cell has accuracy 0.0.

**Reproducibility.** Same seed → same report (bit-identical).

## Non-functional
- Full experiment (train 2 models, evaluate 4 cells each) runs on CPU
  in under 60 seconds for the default config.
- No filesystem access except via `ExperimentReport.save/load`.
- Deterministic given seed.

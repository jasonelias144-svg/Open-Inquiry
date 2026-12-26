# control_gate

MoM-style schema router. Reads only the control stream; selects Top-K schemas.

## Why this Brick exists

Brick 3 gave us typed attention (the firewall primitive). To *use* the
primitive, the architecture must choose which schema (which typed-attention
configuration) to apply at each layer. That choice is what the gate makes.
The gate is content-blind — it routes based on the control signal, not on
content statistics, which is what makes the composed claim (C0) achievable.

The gate is the "database index" of the typed-transformer: given a control
signal, select the relevant schema.

This Brick deliberately does **not** own:
- the firewalled attention (Brick 3)
- the composite model (Brick 5)
- the enforcement of schema wiring (Brick 5)

## The pipeline picture
```

x (B, T, D)          ──► typed_attention(x, kind, schema_m)
│
▼
h (B, T, D)
│
▼
control_state = extract_control_state(h, kind)    ← only CONTROL tokens
│
▼
GateOutput = gate(control_state)                   ← select Top-K schemas
│
▼
selected_schemas (metadata)                        ← Brick 5 uses these

```

If content is perturbed while control tokens are fixed, and Brick 3's firewall
holds, then `control_state` is unchanged, and therefore the gate selection is
unchanged. That is the composed claim.

## Public API

### `extract_control_state(h, kind) -> Tensor[B, D]`
Mean-pool over positions where `normalize_kind(kind[i]) == "control"`. Raises
`ValueError` if no control positions exist.

### `ControlGate(d_model, schema_registry, top_k=1, num_hidden=0)`
- `top_k`: how many schemas to select per batch item.
- `num_hidden`: 0 = direct linear router; > 0 = two-layer MLP with GELU.
- `forward(control_state) -> GateOutput`
- `forward_from_hidden(h, kind) -> GateOutput` (convenience: extract + forward)

### `GateOutput`
Frozen dataclass: `scores` (B, N), `selected_indices` (B, top_k), `weights`
(B, top_k), `aux_loss`. Helper: `selected_schema_names(registry) ->
list[list[str]]`.

## Usage

```python
import torch
from typed_attention import (
    AttentionSchema, SchemaRegistry, TypedAttention, TypedKind, Wiring,
)
from control_gate import ControlGate, extract_control_state

schemas = SchemaRegistry([
    AttentionSchema("sees_control", True, False, Wiring.BOTH),
    AttentionSchema("strict", False, True, Wiring.CONTENT_STREAM),
    AttentionSchema("causal", True, True, Wiring.BOTH),
])

attn = TypedAttention(d_model=16, n_heads=4)
gate = ControlGate(d_model=16, schema_registry=schemas, top_k=1)

x = torch.randn(2, 6, 16)
kind = [TypedKind.CONTENT, TypedKind.CONTENT, TypedKind.CONTROL,
        TypedKind.CONTENT, TypedKind.CONTROL, TypedKind.CONTENT]

# Pipeline: attention produces h, then extract control state, then route
h = attn(x, kind, schemas.get("sees_control"))
gate_out = gate.forward_from_hidden(h, kind)
print(gate_out.selected_schema_names(schemas))  # e.g. [["causal"], ["sees_control"]]
```

Design rationale

Why mean-pool over control positions? The control stream may have multiple
control tokens (e.g., a language directive token and a formatting token). Mean
pooling aggregates them into one vector without picking a particular position
as canonical. Alternatives — first control token, max-pool, learned pooling —
are all valid; mean is the simplest and does not privilege any position.

Why is extract_control_state separate from ControlGate? Because it is
a pure function that depends only on h and kind, and it is worth testing
in isolation. Composing two pure functions is easier to reason about than a
single class with a hidden extraction step.

Why a linear router by default? For a small experiment, a linear router
is the minimal parameterization. num_hidden > 0 gives an MLP option but
introduces more to debug. Start simple.

Why Switch-style load-balancing? Top-K routing tends to collapse: the
router learns to always pick one schema, and then the other schemas never
train. The load-balancing loss (f_i · P_i summed over schemas) penalizes this
by encouraging uniform routing. Standard MoE technique.

Why top-1 for aux_loss even when top_k > 1? The Switch formula is
naturally top-1. Generalizing to top_k requires more care (how to count
"load" when a token goes to multiple schemas?). For the experiment, top-1
aux_loss is a reasonable approximation; top_k > 1 still benefits from
reduced collapse.

Running tests

```bash
python -m pytest tests/ -v
```

Conformance

· 7 artifacts, 8 required properties: all satisfied.
· Falsifiable claim present and tested (tests/claims/test_pipeline_invariance.py).
· Composition test with Bricks 3 and 2.


from dataclasses import dataclass

import torch
import torch.nn as nn
import torch.nn.functional as F

from typed_attention import SchemaRegistry

from .control_state import extract_control_state


@dataclass
class GateOutput:
    """Result of a ControlGate forward pass."""
    scores: torch.Tensor            # (B, N) pre-softmax logits
    selected_indices: torch.Tensor  # (B, top_k) int64 into registry.all()
    weights: torch.Tensor           # (B, top_k) float, softmax over top_k
    aux_loss: torch.Tensor          # scalar

    def selected_schema_names(self, registry: SchemaRegistry) -> list[list[str]]:
        """Human-readable schema names for each batch item."""
        names = registry.names()
        return [
            [names[i] for i in row.tolist()]
            for row in self.selected_indices
        ]


class ControlGate(nn.Module):
    """MoM-style schema router. Reads only the control state.

    Parameters:
        d_model:         input dimension (matches typed_attention output)
        schema_registry: SchemaRegistry from Brick 3 (fixed at construction)
        top_k:           how many schemas to select per batch item
        num_hidden:      0 -> direct linear router; >0 -> MLP with GELU
    """
    def __init__(self, d_model: int, schema_registry: SchemaRegistry,
                 top_k: int = 1, num_hidden: int = 0):
        super().__init__()
        if not isinstance(schema_registry, SchemaRegistry):
            raise TypeError(
                f"schema_registry must be SchemaRegistry, "
                f"got {type(schema_registry).__name__}")
        n_schemas = len(schema_registry.all())
        if top_k < 1 or top_k > n_schemas:
            raise ValueError(
                f"top_k must be in [1, {n_schemas}], got {top_k}")
        if num_hidden < 0:
            raise ValueError(f"num_hidden must be >= 0, got {num_hidden}")

        self.d_model = d_model
        self.schema_registry = schema_registry
        self.top_k = top_k
        self.n_schemas = n_schemas

        if num_hidden == 0:
            self.router = nn.Linear(d_model, n_schemas)
        else:
            self.router = nn.Sequential(
                nn.Linear(d_model, num_hidden),
                nn.GELU(),
                nn.Linear(num_hidden, n_schemas),
            )

    def forward(self, control_state: torch.Tensor) -> GateOutput:
        if control_state.dim() != 2:
            raise ValueError(
                f"control_state must be (B, d_model), "
                f"got {tuple(control_state.shape)}")
        if control_state.shape[1] != self.d_model:
            raise ValueError(
                f"control_state dim {control_state.shape[1]} != "
                f"d_model {self.d_model}")
        B = control_state.shape[0]

        scores = self.router(control_state)               # (B, N)

        top_scores, top_indices = torch.topk(
            scores, self.top_k, dim=-1, largest=True, sorted=True)
        weights = F.softmax(top_scores, dim=-1)           # (B, top_k)

        # Switch-style load-balance loss (top-1 fraction vs soft prob mean).
        # f_i = fraction of batch routed (top-1) to schema i.
        # P_i = mean softmax prob of schema i over batch.
        # aux_loss = N * sum_i(f_i * P_i).  Lower is more balanced.
        with torch.no_grad():
            top1 = top_indices[:, 0]
            one_hot = F.one_hot(top1, num_classes=self.n_schemas).float()
            f_i = one_hot.mean(dim=0)                     # (N,) no grad
        probs = F.softmax(scores, dim=-1)                 # (B, N)
        P_i = probs.mean(dim=0)                           # (N,) has grad
        aux_loss = self.n_schemas * (f_i * P_i).sum()

        return GateOutput(
            scores=scores,
            selected_indices=top_indices,
            weights=weights,
            aux_loss=aux_loss,
        )

    def forward_from_hidden(self, h: torch.Tensor, kind) -> GateOutput:
        """Convenience: extract control state from h+kind, then forward."""
        cs = extract_control_state(h, kind)
        return self.forward(cs)

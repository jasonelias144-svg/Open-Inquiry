from enum import Enum
from typing import Sequence

import torch


class TypedKind(Enum):
    """The two kinds of position in typed attention."""
    CONTENT = "content"
    CONTROL = "control"


VALID_KINDS = {"content", "control"}


def normalize_kind(kind) -> str:
    """Normalize to 'content' or 'control'.

    Accepts:
      - str: 'content' or 'control' (anything else -> 'content')
      - TypedKind
      - any object with `.value` in VALID_KINDS (e.g., TokenKind.CONTROL
        from Brick 1 has .value == 'control')
      - anything else -> 'content'
    """
    if isinstance(kind, str):
        return kind if kind in VALID_KINDS else "content"
    value = getattr(kind, "value", None)
    if value in VALID_KINDS:
        return value
    return "content"


def build_mask(kind: Sequence, schema) -> torch.Tensor:
    """Build the effective (T, T) boolean attention mask.

    Firewall rule:
      CONTROL  attends to CONTROL only.
      CONTENT  attends to CONTENT, and to CONTROL iff
               schema.content_attends_control.
      Both rules are modulo schema.causal.

    Invariant: mask[i, i] is always True (self-attention always allowed).
    """
    n = len(kind)
    norms = [normalize_kind(k) for k in kind]

    is_ctrl = torch.tensor([k == "control" for k in norms], dtype=torch.bool)

    # Broadcast: ctrl_ctrl[i,j] = is_ctrl[i] & is_ctrl[j], etc.
    ctrl_ctrl = is_ctrl.unsqueeze(1) & is_ctrl.unsqueeze(0)
    content_content = (~is_ctrl).unsqueeze(1) & (~is_ctrl).unsqueeze(0)
    content_ctrl = (~is_ctrl).unsqueeze(1) & is_ctrl.unsqueeze(0)

    # Base allowed edges (before causal).
    mask = ctrl_ctrl | content_content
    if schema.content_attends_control:
        mask = mask | content_ctrl
    # Note: ctrl_content is never allowed — that's the firewall.

    if schema.causal:
        causal = torch.tril(torch.ones(n, n, dtype=torch.bool))
        mask = mask & causal

    return mask

"""Two model variants: TypedGatedModel (treatment) and UntypedModel (baseline)."""
import torch
import torch.nn as nn

from embeddings import Embedding
from typed_attention import TypedAttention, TypedKind
from control_gate import ControlGate, extract_control_state

from .data import VOCAB_SIZE, experiment_schemas


DEFAULT_D_MODEL = 32
DEFAULT_N_HEADS = 4
DEFAULT_MAX_LEN = 16
DEFAULT_FFN_INNER = 128
DEFAULT_TOP_K = 1


class TypedGatedModel(nn.Module):
    """Treatment model: typed attention + control gate + per-schema lang_bias."""
    def __init__(self, vocab_size: int = VOCAB_SIZE,
                 d_model: int = DEFAULT_D_MODEL,
                 n_heads: int = DEFAULT_N_HEADS,
                 max_len: int = DEFAULT_MAX_LEN,
                 ffn_inner: int = DEFAULT_FFN_INNER,
                 top_k: int = DEFAULT_TOP_K):
        super().__init__()
        self.schemas = experiment_schemas()
        self.embed = Embedding(vocab_size, d_model, max_len=max_len,
                               padding_idx=0)
        self.attn = TypedAttention(d_model, n_heads)
        self.gate = ControlGate(d_model, self.schemas, top_k=top_k)
        self.ln1 = nn.LayerNorm(d_model)
        self.ln2 = nn.LayerNorm(d_model)
        self.ffn = nn.Sequential(
            nn.Linear(d_model, ffn_inner),
            nn.ReLU(),
            nn.Linear(ffn_inner, d_model),
        )
        self.W_out = nn.Linear(d_model, vocab_size)
        self.lang_bias = nn.Parameter(
            torch.zeros(len(self.schemas.all()), vocab_size))
        self.default_schema = self.schemas.get("en")   # any schema works;
                                                       # firewall is the point

    def forward(self, ids: torch.LongTensor,
                kind: list[str]) -> torch.Tensor:
        logits, _ = self.forward_with_aux(ids, kind)
        return logits

    def forward_with_aux(self, ids: torch.LongTensor,
                         kind: list[str]) -> tuple[torch.Tensor, torch.Tensor]:
        x = self.embed(ids)                             # (B, T, D)
        h = self.attn(x, kind, self.default_schema)     # (B, T, D)
        h = self.ln1(h + x)

        # Extract control state — mean over CONTROL positions in h.
        # Since TypedAttention's firewall ensures control positions attend
        # only to control, this state is a clean function of control tokens.
        ctrl_state = extract_control_state(h, kind)     # (B, D)
        gate_out = self.gate(ctrl_state)                # GateOutput
        schema_idx = gate_out.selected_indices[:, 0]    # (B,)
        lb = self.lang_bias[schema_idx]                 # (B, V)

        h2 = self.ffn(h)
        h2 = self.ln2(h2 + h)
        logits = self.W_out(h2)                         # (B, T, V)
        logits = logits + lb.unsqueeze(1)               # broadcast over T

        return logits, gate_out.scores


class UntypedModel(nn.Module):
    """Baseline: same shapes, no gate, no firewall, no lang_bias."""
    def __init__(self, vocab_size: int = VOCAB_SIZE,
                 d_model: int = DEFAULT_D_MODEL,
                 n_heads: int = DEFAULT_N_HEADS,
                 max_len: int = DEFAULT_MAX_LEN,
                 ffn_inner: int = DEFAULT_FFN_INNER):
        super().__init__()
        self.schemas = experiment_schemas()
        self.embed = Embedding(vocab_size, d_model, max_len=max_len,
                               padding_idx=0)
        self.attn = TypedAttention(d_model, n_heads)
        self.ln1 = nn.LayerNorm(d_model)
        self.ln2 = nn.LayerNorm(d_model)
        self.ffn = nn.Sequential(
            nn.Linear(d_model, ffn_inner),
            nn.ReLU(),
            nn.Linear(ffn_inner, d_model),
        )
        self.W_out = nn.Linear(d_model, vocab_size)
        # Use a schema with causal=False; kind is all-content so firewall is
        # never triggered. This is equivalent to standard bidirectional
        # multi-head attention.
        self.default_schema = self.schemas.get("en")

    def forward(self, ids: torch.LongTensor) -> torch.Tensor:
        B, T = ids.shape
        kind = ["content"] * T                    # no control positions
        x = self.embed(ids)
        h = self.attn(x, kind, self.default_schema)
        h = self.ln1(h + x)
        h2 = self.ffn(h)
        h2 = self.ln2(h2 + h)
        logits = self.W_out(h2)
        return logits

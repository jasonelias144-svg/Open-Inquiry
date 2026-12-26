"""Minimal training loop and evaluator."""
import random

import torch
import torch.nn.functional as F

from .data import Example, LANG_OF, SCHEMA_FOR_LANG


def _batches(examples: list[Example], batch_size: int, seed: int):
    rng = random.Random(seed)
    idx = list(range(len(examples)))
    rng.shuffle(idx)
    for start in range(0, len(idx), batch_size):
        yield [examples[i] for i in idx[start:start + batch_size]]


def _to_tensors(batch: list[Example], device):
    ids = torch.tensor([e.input_ids for e in batch], dtype=torch.long,
                       device=device)
    # kind is shared across batch items (all examples have same kind vector)
    kind = list(batch[0].kind)
    target = torch.tensor([e.target for e in batch], dtype=torch.long,
                          device=device)
    ctrl_lang = torch.tensor([e.ctrl_lang for e in batch],
                             dtype=torch.long, device=device)
    return ids, kind, target, ctrl_lang


def _train_step_typed(model, batch, optimizer, device, aux_weight=0.5):
    ids, kind, target, ctrl_lang = _to_tensors(batch, device)
    logits, gate_scores = model.forward_with_aux(ids, kind)
    last_logits = logits[:, -1, :]                           # (B, V)
    ce = F.cross_entropy(last_logits, target)

    # Auxiliary: gate should route to schema matching ctrl_lang.
    schema_target = ctrl_lang.clone()
    for lang, sidx in SCHEMA_FOR_LANG.items():
        schema_target[ctrl_lang == lang] = sidx
    aux = F.cross_entropy(gate_scores, schema_target)

    loss = ce + aux_weight * aux
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    return loss.item(), ce.item(), aux.item()


def _train_step_untyped(model, batch, optimizer, device):
    ids, _, target, _ = _to_tensors(batch, device)
    logits = model(ids)
    last_logits = logits[:, -1, :]
    ce = F.cross_entropy(last_logits, target)
    optimizer.zero_grad()
    ce.backward()
    optimizer.step()
    return ce.item()


def train_model(model, examples: list[Example], *,
                is_typed: bool,
                n_epochs: int = 30,
                batch_size: int = 32,
                lr: float = 1e-3,
                seed: int = 0,
                device: str = "cpu",
                aux_weight: float = 0.5) -> None:
    """Train in-place. Deterministic given seed."""
    torch.manual_seed(seed)
    model.to(device)
    model.train()
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)

    for epoch in range(n_epochs):
        for batch in _batches(examples, batch_size, seed + epoch):
            if is_typed:
                _train_step_typed(model, batch, optimizer, device, aux_weight)
            else:
                _train_step_untyped(model, batch, optimizer, device)


@torch.no_grad()
def evaluate(model, examples: list[Example], *,
             is_typed: bool,
             device: str = "cpu") -> dict[tuple[int, int], float]:
    """Return { (content_lang, ctrl_lang) -> output-language accuracy }.

    Output-language accuracy = fraction of predictions whose lang_id
    matches ctrl_lang.
    """
    model.eval()
    per_cell_correct: dict[tuple[int, int], int] = {}
    per_cell_total: dict[tuple[int, int], int] = {}

    for example in examples:
        ids = torch.tensor([example.input_ids], dtype=torch.long,
                           device=device)
        if is_typed:
            logits = model(ids, list(example.kind))
        else:
            logits = model(ids)
        pred = int(logits[0, -1].argmax().item())
        pred_lang = LANG_OF.get(pred, -1)

        cell = (example.content_lang, example.ctrl_lang)
        per_cell_total[cell] = per_cell_total.get(cell, 0) + 1
        if pred_lang == example.ctrl_lang:
            per_cell_correct[cell] = per_cell_correct.get(cell, 0) + 1

    return {
        cell: per_cell_correct.get(cell, 0) / per_cell_total[cell]
        for cell in per_cell_total
    }

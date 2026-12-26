import torch

from typed_attention.mask import normalize_kind


def extract_control_state(h: torch.Tensor, kind) -> torch.Tensor:
    """Mean-pool `h` over CONTROL positions.

    h:    (B, T, D) float
    kind: sequence of length T; each entry normalizable to content/control
    Returns: (B, D) float — mean of the CONTROL positions.

    Raises ValueError if h is not 3D, len(kind) != T, or no CONTROL positions.
    """
    if h.dim() != 3:
        raise ValueError(
            f"expected h of shape (B, T, D), got {tuple(h.shape)}")
    B, T, D = h.shape
    if len(kind) != T:
        raise ValueError(f"len(kind)={len(kind)} != T={T}")

    control_mask = torch.tensor(
        [normalize_kind(k) == "control" for k in kind],
        dtype=torch.bool, device=h.device,
    )
    if not control_mask.any():
        raise ValueError("no control positions in kind")

    return h[:, control_mask, :].mean(dim=1)      # (B, D)

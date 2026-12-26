from typing import Sequence

from .token import Token
from .vocab import Vocab


class Tokenizer:
    """Encode/decode between sequences of Token and sequences of int.

    Stateless except for the Vocab reference. All methods are pure.
    """
    def __init__(self, vocab: Vocab) -> None:
        self._vocab = vocab

    @property
    def vocab(self) -> Vocab:
        return self._vocab

    def encode(self, seq: Sequence[Token]) -> list[int]:
        out: list[int] = []
        for i, t in enumerate(seq):
            if not self._vocab.contains(t):
                raise KeyError(
                    f"token at position {i} not in vocab: {t!r}")
            out.append(t.token_id)
        return out

    def decode(self, ids: Sequence[int]) -> list[Token]:
        return [self._vocab.lookup(i) for i in ids]

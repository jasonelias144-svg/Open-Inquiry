from typing import Iterable

from .token import Token


class Vocab:
    """Immutable bijection between token_id and Token.

    Construction raises ValueError on duplicate token_id or empty input.
    """
    def __init__(self, tokens: Iterable[Token]) -> None:
        by_id: dict[int, Token] = {}
        for t in tokens:
            if not isinstance(t, Token):
                raise TypeError(f"expected Token, got {type(t).__name__}")
            if t.token_id in by_id:
                raise ValueError(
                    f"duplicate token_id {t.token_id} "
                    f"(existing={by_id[t.token_id]!r}, new={t!r})")
            by_id[t.token_id] = t
        if not by_id:
            raise ValueError("Vocab cannot be empty")
        self._by_id = by_id

    def size(self) -> int:
        return len(self._by_id)

    def lookup(self, token_id: int) -> Token:
        try:
            return self._by_id[token_id]
        except KeyError:
            raise KeyError(f"unknown token_id: {token_id}") from None

    def contains(self, token: Token) -> bool:
        """True iff `token` is registered here (full field equality)."""
        existing = self._by_id.get(token.token_id)
        return existing is not None and existing == token

    def tokens(self) -> list[Token]:
        """All tokens, ordered by token_id ascending."""
        return [self._by_id[i] for i in sorted(self._by_id)]

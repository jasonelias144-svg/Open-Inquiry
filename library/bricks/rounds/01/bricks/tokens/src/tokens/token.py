from dataclasses import dataclass

from .token_kind import TokenKind


@dataclass(frozen=True)
class Token:
    """A single vocab entry.

    Fields:
        token_id:      integer index; unique within a Vocab.
        kind:          what kind of token this is.
        surface:       human-readable surface form.
        lang_id:       for CONTENT: which language the surface is in.
                       None for CONTROL and SPECIAL.
        content_id:    for CONTENT: which semantic content it represents.
                       None for CONTROL and SPECIAL.
        control_lang:  for CONTROL: target output language.
                       None for CONTENT and SPECIAL.

    Kind/metadata consistency is validated at construction. A Token with
    inconsistent metadata raises ValueError.
    """
    token_id: int
    kind: TokenKind
    surface: str
    lang_id: int | None = None
    content_id: int | None = None
    control_lang: int | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.token_id, int) or self.token_id < 0:
            raise ValueError(
                f"token_id must be a non-negative int, got {self.token_id!r}")
        if not isinstance(self.surface, str) or not self.surface:
            raise ValueError("surface must be a non-empty str")

        if self.kind is TokenKind.CONTENT:
            if self.lang_id is None or self.content_id is None:
                raise ValueError(
                    "CONTENT token requires both lang_id and content_id")
            if self.control_lang is not None:
                raise ValueError("CONTENT token cannot have control_lang")
        elif self.kind is TokenKind.CONTROL:
            if self.control_lang is None:
                raise ValueError("CONTROL token requires control_lang")
            if self.lang_id is not None or self.content_id is not None:
                raise ValueError(
                    "CONTROL token cannot have lang_id or content_id")
        elif self.kind is TokenKind.SPECIAL:
            if (self.lang_id is not None
                    or self.content_id is not None
                    or self.control_lang is not None):
                raise ValueError(
                    "SPECIAL token cannot have lang_id, content_id, or "
                    "control_lang")
        else:
            raise ValueError(f"unknown TokenKind: {self.kind!r}")

from enum import Enum


class TokenKind(Enum):
    """The three kinds of Token in the experiment's vocab.

    CONTENT  — a semantic content realized in a specific language.
    CONTROL  — a directive specifying the output language.
    SPECIAL  — a structural token (BOS/EOS/PAD/SEP); no language or content.
    """
    CONTENT = "content"
    CONTROL = "control"
    SPECIAL = "special"

from dataclasses import dataclass
from enum import Enum
from typing import Iterable


class Wiring(Enum):
    """Where a schema's output may be read downstream (Brick 4 enforces)."""
    CONTENT_STREAM = "content"
    CONTROL_STREAM = "control"
    BOTH = "both"


@dataclass(frozen=True)
class AttentionSchema:
    """A typed-attention schema.

    name: what this schema is called (unique within a registry).
    content_attends_control: whether CONTENT positions may attend to
        CONTROL positions. The firewall always forbids CONTROL attending
        to CONTENT, regardless of this flag.
    causal: whether the mask is causal (j <= i). No causal means any
        allowed edge is permitted regardless of relative position.
    wiring: which downstream stream may read this schema's output.
        Metadata only at this Brick; Brick 4 enforces.
    """
    name: str
    content_attends_control: bool
    causal: bool
    wiring: Wiring = Wiring.BOTH

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name:
            raise ValueError("schema name must be a non-empty string")
        if not isinstance(self.content_attends_control, bool):
            raise ValueError(
                f"content_attends_control must be bool, got "
                f"{type(self.content_attends_control).__name__}")
        if not isinstance(self.causal, bool):
            raise ValueError(
                f"causal must be bool, got {type(self.causal).__name__}")
        if not isinstance(self.wiring, Wiring):
            raise ValueError(
                f"wiring must be Wiring, got {type(self.wiring).__name__}")


class SchemaRegistry:
    """Immutable registry of AttentionSchema instances."""
    def __init__(self, schemas: Iterable[AttentionSchema]) -> None:
        by_name: dict[str, AttentionSchema] = {}
        for s in schemas:
            if not isinstance(s, AttentionSchema):
                raise TypeError(
                    f"expected AttentionSchema, got {type(s).__name__}")
            if s.name in by_name:
                raise ValueError(f"duplicate schema name: {s.name!r}")
            by_name[s.name] = s
        if not by_name:
            raise ValueError("SchemaRegistry cannot be empty")
        self._by_name = by_name

    def get(self, name: str) -> AttentionSchema:
        try:
            return self._by_name[name]
        except KeyError:
            raise KeyError(f"unknown schema: {name!r}") from None

    def names(self) -> list[str]:
        return sorted(self._by_name.keys())

    def all(self) -> list[AttentionSchema]:
        return [self._by_name[n] for n in self.names()]

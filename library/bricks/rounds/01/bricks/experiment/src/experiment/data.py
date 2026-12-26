"""Synthetic language-controlled dataset."""
import random
from dataclasses import dataclass

# Vocabulary layout
PAD, BOS, EOS, SEP = 0, 1, 2, 3
EN_CONTENT = {0: 10, 1: 11, 2: 12, 3: 13}
FR_CONTENT = {0: 20, 1: 21, 2: 22, 3: 23}
CONTENT_BY_CID_AND_LANG = {
    0: {0: EN_CONTENT[0], 1: FR_CONTENT[0]},
    1: {0: EN_CONTENT[1], 1: FR_CONTENT[1]},
    2: {0: EN_CONTENT[2], 1: FR_CONTENT[2]},
    3: {0: EN_CONTENT[3], 1: FR_CONTENT[3]},
}
CTRL_TOKEN = {0: 30, 1: 31}
CONTENT_TOKENS = {0: list(EN_CONTENT.values()), 1: list(FR_CONTENT.values())}
VOCAB_SIZE = 32   # room for growth; only 0-31 used

LANG_OF = {**{t: 0 for t in EN_CONTENT.values()},
           **{t: 1 for t in FR_CONTENT.values()}}
CID_OF = {**{t: cid for cid, t in EN_CONTENT.items()},
          **{t: cid for cid, t in FR_CONTENT.items()}}


@dataclass(frozen=True)
class Example:
    input_ids: tuple[int, ...]
    kind: tuple[str, ...]
    target: int
    content_lang: int   # language of content tokens
    ctrl_lang: int      # language of control token

    def __post_init__(self) -> None:
        if len(self.input_ids) != len(self.kind):
            raise ValueError(
                f"input_ids len {len(self.input_ids)} != kind len {len(self.kind)}")
        if self.target not in LANG_OF:
            raise ValueError(
                f"target {self.target} is not a content token")
        if LANG_OF[self.target] != self.ctrl_lang:
            raise ValueError(
                f"target lang {LANG_OF[self.target]} != ctrl_lang "
                f"{self.ctrl_lang}")
        if self.content_lang not in (0, 1):
            raise ValueError(f"content_lang must be 0 or 1")
        if self.ctrl_lang not in (0, 1):
            raise ValueError(f"ctrl_lang must be 0 or 1")


def generate_example(rng: random.Random, matched: bool) -> Example:
    lang = rng.randint(0, 1)
    ctrl_lang = lang if matched else 1 - lang
    cid = rng.randint(0, 3)
    target_cid = (cid + 1) % 4

    content_0 = CONTENT_BY_CID_AND_LANG[cid][lang]
    content_1 = rng.choice(CONTENT_TOKENS[lang])
    content_2 = rng.choice(CONTENT_TOKENS[lang])
    ctrl = CTRL_TOKEN[ctrl_lang]
    target = CONTENT_BY_CID_AND_LANG[target_cid][ctrl_lang]

    input_ids = (BOS, content_0, content_1, content_2, SEP, ctrl, SEP)
    kind = ("content", "content", "content", "content",
            "content", "control", "content")
    return Example(
        input_ids=input_ids,
        kind=kind,
        target=target,
        content_lang=lang,
        ctrl_lang=ctrl_lang,
    )


def generate_dataset(n_examples: int, seed: int = 0,
                     matched_prob: float = 1.0) -> list[Example]:
    if n_examples <= 0:
        raise ValueError(f"n_examples must be > 0, got {n_examples}")
    if not (0.0 <= matched_prob <= 1.0):
        raise ValueError(
            f"matched_prob must be in [0, 1], got {matched_prob}")
    rng = random.Random(seed)
    out: list[Example] = []
    for _ in range(n_examples):
        matched = rng.random() < matched_prob
        out.append(generate_example(rng, matched))
    return out


def split_dataset(examples: list[Example], test_frac: float = 0.2,
                  seed: int = 0) -> tuple[list[Example], list[Example]]:
    if not (0.0 < test_frac < 1.0):
        raise ValueError(f"test_frac must be in (0, 1), got {test_frac}")
    rng = random.Random(seed)
    shuffled = list(examples)
    rng.shuffle(shuffled)
    n_test = int(len(shuffled) * test_frac)
    return shuffled[n_test:], shuffled[:n_test]


# A prebuilt schema registry for the experiment: two schemas, one per language.
def experiment_schemas():
    from typed_attention import AttentionSchema, SchemaRegistry, Wiring
    return SchemaRegistry([
        AttentionSchema(name="en", content_attends_control=True,
                        causal=False, wiring=Wiring.BOTH),
        AttentionSchema(name="fr", content_attends_control=True,
                        causal=False, wiring=Wiring.BOTH),
    ])


SCHEMA_FOR_LANG = {0: 0, 1: 1}  # language 0 -> schema index 0, language 1 -> 1

"""Forward-looking composition test: encode output is compatible with what
Brick 2 (embeddings) will expect.

This test does not depend on Brick 2. It uses a minimal mock embedding table
of size vocab.size() and verifies that encode() output can be used to index it,
which is exactly the contract Brick 2 will rely on.
"""
from tokens import Token, TokenKind
from tests._helpers import sample_tokenizer, sample_tokens


class _MockEmbeddingTable:
    """Stand-in for what Brick 2 will do: index a fixed table by token_id."""
    def __init__(self, vocab_size: int, dim: int = 8):
        self.table = [[float(i + j) for j in range(dim)] for i in range(vocab_size)]
        self.dim = dim

    def embed(self, ids: list[int]) -> list[list[float]]:
        for i in ids:
            if not (0 <= i < len(self.table)):
                raise IndexError(f"id {i} out of range for embedding table")
        return [self.table[i] for i in ids]


def test_encode_output_is_tensor_compatible():
    """encode() returns list[int]; ids are in [0, vocab.size())."""
    tok = sample_tokenizer()
    ids = tok.encode(sample_tokens())
    assert isinstance(ids, list)
    assert all(isinstance(i, int) for i in ids)
    vocab_size = tok.vocab.size()
    assert all(0 <= i < vocab_size for i in ids)


def test_encode_output_indexes_mock_embedding_table():
    """Composition with a mock embedding table: the exact thing Brick 2 does."""
    tok = sample_tokenizer()
    tokens = sample_tokens()
    emb = _MockEmbeddingTable(vocab_size=tok.vocab.size(), dim=8)

    seq = [tokens[1], tokens[4], tokens[10], tokens[2]]  # bos cat respond_en eos
    ids = tok.encode(seq)
    vectors = emb.embed(ids)

    assert len(vectors) == len(seq)
    assert all(len(v) == 8 for v in vectors)


def test_batch_shapes():
    """The natural batch shape: list of sequences -> list of id-lists."""
    tok = sample_tokenizer()
    tokens = sample_tokens()
    batch = [
        [tokens[1], tokens[4], tokens[10], tokens[2]],
        [tokens[1], tokens[5], tokens[11], tokens[2]],
    ]
    encoded = [tok.encode(seq) for seq in batch]
    assert all(isinstance(e, list) for e in encoded)
    # Variable lengths are fine: encode does not pad; padding is Brick 2's job.
    assert [len(e) for e in encoded] == [len(seq) for seq in batch]


def test_control_token_roundtrip_in_context():
    """The critical case for C0: a control token encodes and decodes cleanly,
    and its control_lang metadata is preserved."""
    tok = sample_tokenizer()
    tokens = sample_tokens()
    en_control = tokens[10]   # respond_en, control_lang=0
    fr_control = tokens[11]   # respond_fr, control_lang=1

    ids = tok.encode([en_control, fr_control])
    decoded = tok.decode(ids)
    assert decoded[0].control_lang == 0
    assert decoded[1].control_lang == 1
    assert decoded[0].kind is TokenKind.CONTROL
    assert decoded[1].kind is TokenKind.CONTROL

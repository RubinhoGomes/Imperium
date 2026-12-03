import pytest

from core import Block, Blockchain
from core.blockchain import GENESIS_PREVIOUS_HASH

DIFFICULTY = 2


@pytest.fixture
def chain() -> Blockchain:
    bc = Blockchain(difficulty=DIFFICULTY)
    bc.add_block(["primeiro"])
    bc.add_block(["segundo"])
    return bc


# --- Block -----------------------------------------------------------------

def test_hash_is_deterministic():
    a = Block(index=1, previous_hash="abc", data=["x"], timestamp=1.0)
    b = Block(index=1, previous_hash="abc", data=["x"], timestamp=1.0)
    assert a.hash == b.hash
    assert len(a.hash) == 64


def test_hash_changes_when_content_changes():
    block = Block(index=1, previous_hash="abc", data=["x"], timestamp=1.0)
    original = block.hash
    block.data = ["y"]
    assert block.calculate_hash() != original


def test_mine_satisfies_difficulty():
    block = Block(index=1, previous_hash="abc", data=["x"], timestamp=1.0)
    block.mine(3)
    assert block.hash.startswith("000")
    assert block.hash == block.calculate_hash()


def test_block_dict_roundtrip():
    block = Block(index=1, previous_hash="abc", data=["x"], timestamp=1.0)
    block.mine(1)
    assert Block.from_dict(block.to_dict()) == block


# --- Blockchain ------------------------------------------------------------

def test_genesis_block():
    bc = Blockchain(difficulty=DIFFICULTY)
    genesis = bc.chain[0]
    assert len(bc) == 1
    assert genesis.index == 0
    assert genesis.previous_hash == GENESIS_PREVIOUS_HASH
    assert genesis.hash.startswith("0" * DIFFICULTY)


def test_add_block_links_to_previous(chain):
    assert len(chain) == 3
    for i in range(1, len(chain)):
        assert chain.chain[i].index == i
        assert chain.chain[i].previous_hash == chain.chain[i - 1].hash
        assert chain.chain[i].hash.startswith("0" * DIFFICULTY)


def test_valid_chain(chain):
    assert chain.is_valid()


def test_tampered_data_invalidates_chain(chain):
    chain.chain[1].data = ["adulterado"]
    assert not chain.is_valid()


def test_tampered_and_rehashed_block_breaks_link(chain):
    chain.chain[1].data = ["adulterado"]
    chain.chain[1].mine(DIFFICULTY)
    # O bloco 1 é válido por si, mas o bloco 2 aponta para o hash antigo.
    assert not chain.is_valid()


def test_missing_proof_of_work_invalidates_chain():
    bc = Blockchain(difficulty=DIFFICULTY)
    unmined = Block(index=1, previous_hash=bc.last_block.hash, data=["x"])
    while unmined.hash.startswith("0" * DIFFICULTY):
        unmined.timestamp += 1
        unmined.hash = unmined.calculate_hash()
    bc.chain.append(unmined)
    assert not bc.is_valid()


def test_wrong_index_invalidates_chain(chain):
    chain.chain[2].index = 5
    chain.chain[2].mine(DIFFICULTY)
    assert not chain.is_valid()


def test_negative_difficulty_rejected():
    with pytest.raises(ValueError):
        Blockchain(difficulty=-1)


def test_to_json_contains_all_blocks(chain):
    import json

    payload = json.loads(chain.to_json())
    assert payload["difficulty"] == DIFFICULTY
    assert [b["index"] for b in payload["chain"]] == [0, 1, 2]

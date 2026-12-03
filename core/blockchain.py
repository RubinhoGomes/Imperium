"""A cadeia de blocos: criação, mineração e validação."""

from __future__ import annotations

import json
from typing import Any

from core.block import Block

GENESIS_PREVIOUS_HASH = "0" * 64
GENESIS_TIMESTAMP = 0.0


class Blockchain:
    """Cadeia de blocos com prova de trabalho de dificuldade fixa."""

    def __init__(self, difficulty: int = 3) -> None:
        if difficulty < 0:
            raise ValueError("A dificuldade não pode ser negativa.")
        self.difficulty = difficulty
        self.chain: list[Block] = [self._create_genesis_block()]

    def _create_genesis_block(self) -> Block:
        genesis = Block(
            index=0,
            previous_hash=GENESIS_PREVIOUS_HASH,
            data=["Genesis Block"],
            timestamp=GENESIS_TIMESTAMP,
        )
        genesis.mine(self.difficulty)
        return genesis

    @property
    def last_block(self) -> Block:
        return self.chain[-1]

    def add_block(self, data: list[Any] | None = None) -> Block:
        """Cria, minera e adiciona um novo bloco ao fim da cadeia."""
        block = Block(
            index=len(self.chain),
            previous_hash=self.last_block.hash,
            data=list(data or []),
        )
        block.mine(self.difficulty)
        self.chain.append(block)
        return block

    def is_valid(self) -> bool:
        """Verifica integridade de hashes, prova de trabalho, índices e ligações."""
        target = "0" * self.difficulty
        for i, block in enumerate(self.chain):
            expected_previous = (
                GENESIS_PREVIOUS_HASH if i == 0 else self.chain[i - 1].hash
            )
            if (
                block.index != i
                or block.previous_hash != expected_previous
                or block.hash != block.calculate_hash()
                or not block.hash.startswith(target)
            ):
                return False
        return True

    def to_dict(self) -> dict[str, Any]:
        return {
            "difficulty": self.difficulty,
            "chain": [block.to_dict() for block in self.chain],
        }

    def to_json(self, indent: int | None = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)

    def __len__(self) -> int:
        return len(self.chain)

    def __str__(self) -> str:
        return "\n\n".join(str(block) for block in self.chain)

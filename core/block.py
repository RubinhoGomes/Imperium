"""Definição de um bloco da cadeia."""

from __future__ import annotations

import hashlib
import json
import time
from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class Block:
    """Um bloco imutável (por convenção) da blockchain.

    O hash cobre todos os campos exceto o próprio ``hash``; qualquer alteração
    ao conteúdo invalida o bloco.
    """

    index: int
    previous_hash: str
    data: list[Any] = field(default_factory=list)
    timestamp: float = field(default_factory=time.time)
    nonce: int = 0
    hash: str = ""

    def __post_init__(self) -> None:
        if not self.hash:
            self.hash = self.calculate_hash()

    def calculate_hash(self) -> str:
        """Calcula o SHA-256 do conteúdo do bloco (serialização JSON canónica)."""
        payload = json.dumps(
            {
                "index": self.index,
                "previous_hash": self.previous_hash,
                "data": self.data,
                "timestamp": self.timestamp,
                "nonce": self.nonce,
            },
            sort_keys=True,
            separators=(",", ":"),
        )
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    def mine(self, difficulty: int) -> None:
        """Prova de trabalho: incrementa o nonce até o hash começar com
        ``difficulty`` zeros."""
        target = "0" * difficulty
        self.nonce = 0
        self.hash = self.calculate_hash()
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, raw: dict[str, Any]) -> Block:
        return cls(**raw)

    def __str__(self) -> str:
        return (
            f"Bloco #{self.index}\n"
            f"  Timestamp:     {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(self.timestamp))}\n"
            f"  Dados:         {self.data}\n"
            f"  Nonce:         {self.nonce}\n"
            f"  Hash anterior: {self.previous_hash}\n"
            f"  Hash:          {self.hash}"
        )

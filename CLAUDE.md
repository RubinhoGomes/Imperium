# Imperium — CLAUDE.md

Blockchain educativa em Python. Objetivo: perceber como funciona uma blockchain,
evoluindo aos poucos e com código simples e legível.

## Regras do projeto

- Só biblioteca standard (`hashlib`, `json`, `time`, `dataclasses`, …). A única
  dependência externa é `pytest`, apenas para testes (`requirements-dev.txt`).
- Código em `snake_case` (PEP 8); cada ficheiro tem uma responsabilidade clara.
- Toda a funcionalidade nova vem com testes em `tests/`.
- Avançar uma fase de cada vez (ver "Próximos passos").

## Como correr

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt

python main.py          # menu interativo
python -m pytest -v     # testes (configuração em pytest.ini)
```

## Arquitetura atual

```
core/
  __init__.py      exporta Block e Blockchain
  block.py         Block: dados, hash SHA-256, prova de trabalho (mine)
  blockchain.py    Blockchain: génese, add_block, is_valid, serialização JSON
  Transaction.py   (legado — será reescrito na fase 1)
  Util.py          (legado — usado pelos rascunhos em modules/)
modules/           (legado — rascunhos de menu, rede e utilizadores; não usados
                    por main.py; serão reescritos nas fases 3 e 4)
main.py            CLI: mostrar cadeia, minerar bloco, validar cadeia
tests/
  test_blockchain.py
```

### Block (`core/block.py`)
- Campos: `index`, `previous_hash`, `data` (lista), `timestamp`, `nonce`, `hash`.
- `calculate_hash()`: SHA-256 de um JSON canónico (`sort_keys`, separadores
  compactos) com todos os campos exceto `hash`.
- `mine(difficulty)`: incrementa `nonce` até o hash começar com `difficulty` zeros.
- `to_dict()` / `from_dict()` para serialização (base para API/rede).

### Blockchain (`core/blockchain.py`)
- Bloco génese determinístico: `previous_hash = "0"*64`, `timestamp = 0`, minerado
  com a dificuldade da cadeia.
- `add_block(data)`: cria o bloco ligado ao último, minera-o e adiciona-o.
- `is_valid()`: para cada bloco verifica índice, ligação ao hash anterior,
  hash recalculado e prova de trabalho.
- Dificuldade fixa por cadeia (por omissão 3; os testes usam 2 para serem rápidos).

## Próximos passos

1. **Transações**
   - `core/transaction.py`: `Transaction(sender, recipient, amount, timestamp)`
     com `to_dict()` e hash próprio.
   - `Blockchain.pending_transactions` + `add_transaction()`; `mine_pending(miner)`
     cria o bloco com as pendentes e uma recompensa de mineração (coinbase).
   - `get_balance(address)` calculado a partir da cadeia; rejeitar saldo insuficiente.
   - (Opcional) raiz de Merkle das transações no cabeçalho do bloco.
2. **Carteiras e assinaturas**
   - `core/wallet.py`: par de chaves; endereço = hash da chave pública.
   - Assinar transações e verificar assinaturas em `is_valid()`/`add_transaction()`.
   - Nota: a stdlib não tem ECDSA/Ed25519 — decidir entre uma implementação
     educativa própria (ex.: Ed25519 puro em Python, só para aprender) ou abrir
     exceção para a biblioteca `cryptography`.
3. **API**
   - HTTP com `http.server` + `json`: `GET /chain`, `POST /transactions`,
     `POST /mine`, `GET /balance/<addr>`.
   - Persistência da cadeia em ficheiro JSON (`Blockchain.from_dict`).
4. **Rede P2P**
   - Registo de nós vizinhos, difusão de blocos e transações (`socket`/HTTP).
   - Consenso: regra da cadeia válida mais longa (`resolve_conflicts`).
   - Substituir os rascunhos em `modules/` (Server, Client, Network, User).

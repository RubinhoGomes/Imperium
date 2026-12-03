"""Interface de linha de comandos simples para a blockchain Imperium."""

from core import Blockchain

MENU = """
=== Imperium ===
1. Mostrar blockchain
2. Minerar bloco
3. Validar cadeia
4. Sair
"""


def main() -> None:
    blockchain = Blockchain(difficulty=3)

    while True:
        print(MENU)
        try:
            option = input("Opção: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if option == "1":
            print(blockchain)
        elif option == "2":
            data = input("Dados do bloco: ").strip()
            block = blockchain.add_block([data] if data else [])
            print(f"Bloco #{block.index} minerado (nonce={block.nonce}): {block.hash}")
        elif option == "3":
            status = "válida" if blockchain.is_valid() else "INVÁLIDA"
            print(f"A cadeia com {len(blockchain)} blocos é {status}.")
        elif option == "4":
            break
        else:
            print("Opção inválida.")

    print("Até à próxima!")


if __name__ == "__main__":
    main()

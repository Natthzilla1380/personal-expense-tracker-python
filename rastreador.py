import csv
from datetime import datetime
from collections import defaultdict

ARQUIVO = "gastos.csv"


def inicializar_arquivo():
    try:
        with open(ARQUIVO, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["data", "tipo", "categoria", "descricao", "valor"])
    except FileExistsError:
        pass


def adicionar_transacao(tipo, categoria, descricao, valor):
    with open(ARQUIVO, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            tipo,
            categoria,
            descricao,
            float(valor)
        ])


def calcular_resumo():
    saldo = 0
    categorias = defaultdict(float)

    with open(ARQUIVO, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            valor = float(row["valor"])

            if row["tipo"] == "receita":
                saldo += valor
                categorias[row["categoria"]] += valor
            else:
                saldo -= valor
                categorias[row["categoria"]] -= valor

    return saldo, categorias


def mostrar_resumo():
    saldo, categorias = calcular_resumo()

    print("\n📊 RESUMO FINANCEIRO")
    print("=" * 30)
    print(f"💰 Saldo atual: R$ {saldo:.2f}\n")

    print("📂 Por categoria:")
    for cat, valor in categorias.items():
        print(f"- {cat}: R$ {valor:.2f}")


def menu():
    while True:
        print("\n=== RASTREADOR DE GASTOS ===")
        print("1. Adicionar receita")
        print("2. Adicionar despesa")
        print("3. Ver resumo")
        print("4. Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            cat = input("Categoria: ")
            desc = input("Descrição: ")
            valor = input("Valor: ")
            adicionar_transacao("receita", cat, desc, valor)
            print("✅ Receita adicionada!")

        elif opcao == "2":
            cat = input("Categoria: ")
            desc = input("Descrição: ")
            valor = input("Valor: ")
            adicionar_transacao("despesa", cat, desc, valor)
            print("❌ Despesa adicionada!")

        elif opcao == "3":
            mostrar_resumo()

        elif opcao == "4":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    inicializar_arquivo()
    menu()
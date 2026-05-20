assentos = [
    ["Livre", "Livre", "Livre"],
    ["Livre", "Livre", "Livre"],
    ["Livre", "Livre", "Livre"]
]

print("Mapa de Assentos:\n")

for linha in assentos:
    print(linha)

linha = int(input("\nEscolha a linha (0 a 2): "))
coluna = int(input("Escolha a coluna (0 a 2): "))

assentos[linha][coluna] = "Ocupado"

print("\nMapa Atualizado:\n")

for linha in assentos:
    print(linha)
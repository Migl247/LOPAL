assentos = [
    ["A1", "A2", "A3"],
    ["B1", "B2", "B3"],
    ["C1", "C2", "C3"]
]

print("Mapa de Assentos:\n")

for linha in assentos:
    for assento in linha:
        print(f"{assento}", end="  ")
    print()
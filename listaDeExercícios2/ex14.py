itens = []
while True:
    item = input("Digite um item para a lista de compras (ou 'sair' para encerrar): ")
    if item.lower() == 'sair':
        break
    itens.append(item)
print(f"Lista de compras: {itens}")


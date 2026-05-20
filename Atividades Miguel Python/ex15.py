produto = input("Digite o nome do produto: ")
quantidade_atual = int(input("Digite a quantidade atual em estoque: "))
quantidade_vendida = int(input("Digite a quantidade vendida: "))
estoque_restante = quantidade_atual - quantidade_vendida
print(f"Estoque restante do produto {produto}: {estoque_restante}")
if estoque_restante < 0:
    print("ALERTA: Estoque negativo!")

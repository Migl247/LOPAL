valor = int(input("Digite o valor do livro: "))
if valor >= 80:
    valorT = valor - valor*0.1
    print(f"Você recebeu um desconto de 10%, valor com desconto: {valorT}R$")
else:
    print(f"valor total: {valor}R$")
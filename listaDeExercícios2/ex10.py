valorb = float(input("Digite o valor da bolsa de auxílio:"))
if valorb < 1000:
    print("Você recebeu um aumento de 15% na bolsa")
    valorb = valorb + (valorb * 0.15)
    print(f"O valor da bolsa de auxílio é: R${valorb:.2f}")
else:
    print("Você recebeu um aumento de 10% na bolsa")
    valorb = valorb + (valorb * 0.10)
    print(f"O valor da bolsa de auxílio é: R${valorb:.2f}")
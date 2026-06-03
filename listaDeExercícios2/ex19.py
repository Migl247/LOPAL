porta = ()
while porta != 80 and porta != 443:
    porta = input("Digite o número de uma porta : ")
    if porta == 80 or porta == 443:
        print(f"Porta liberada!")
    else:
        print(f"Porta bloqueada! Tente novamente.")
IP = int(input("Digite o primeiro octeto de um endereço IP."))
if IP < 127:
    print("Classe A")
elif IP > 127 and IP < 192 :
    print("Classe B")
else:
    print("Classe C")
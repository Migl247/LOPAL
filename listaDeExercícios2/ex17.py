candidato1 = 1
candidato2 = 2
voto = None
while voto != 0:
    voto = int(input("Digite o número do candidato que deseja votar (1 para Bob, 2 para Alice): "))
    if voto == 0:
        print("Votação encerrada.")
        break
    elif voto == 1:
        candidato1 += 1
    elif voto == 2:
        candidato2 += 1
    print(f"Votos atuais: {candidato1} para Bob, {candidato2} para Alice")
if candidato1 > candidato2:
    print("Bob é o vencedor!")  
elif candidato2 > candidato1:
    print("Alice é a vencedora!")
else:
    print("A votação terminou empatada!")


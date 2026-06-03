MB = float(input("Tamanho do arquivo em Megabytes: "))
Mbps = float(input("Qual é a velocidade da internet(em Megabits por segundo): "))
Mbt = MB/Mbps
print(f"O tempo aproximado de download é: {Mbt:.2f} segundos!")
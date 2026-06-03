tempos = [45, 32, 110, 28, 55]
maior_tempo = max(tempos)
menor_tempo = min(tempos)
media = sum(tempos) / len(tempos)

print(f"Maior tempo de resposta: {maior_tempo} ms")
print(f"Menor tempo de resposta: {menor_tempo} ms")
print(f"Média de latência: {media:.2f} ms")

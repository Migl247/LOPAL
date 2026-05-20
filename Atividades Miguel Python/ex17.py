chamados = ["Erro no sistema", "Atualizar servidor", "Resetar senha", "Instalar impressora"]
print("Chamados abertos:")
for chamado in chamados:
    print("-", chamado)
concluido = input("\nDigite o chamado concluído: ")
if concluido in chamados:
    chamados.remove(concluido)
    print("Chamado removido com sucesso!")
else:
    print("Chamado não encontrado.")
print("\nChamados restantes:")
for chamado in chamados:
    print("-", chamado)

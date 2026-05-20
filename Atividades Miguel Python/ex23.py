usuario_correto = "admin"
senha_correta = "1234"
tentativas = 3
usuario = input("Digite o usuário: ")
senha = input("Digite a senha: ")
if usuario == usuario_correto and senha == senha_correta:
    print("Login realizado com sucesso!")
else:
    while tentativas > 0:
        print("Credenciais inválidas. Tente novamente.")
        tentativas -= 1
        usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")
    if usuario == usuario_correto and senha == senha_correta:
        print("Login realizado com sucesso!")
    if tentativas == 0:
            print("Número máximo de tentativas excedido.")
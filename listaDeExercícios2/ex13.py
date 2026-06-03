lista = ["teste@gmail.com", "admin@escola.br", "prof@escola.br", "aluno@escola.br", "dr@gmail.com"]
for email in lista:
    if email.endswith("@escola.br"):
        print(email)
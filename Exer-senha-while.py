senhacorreta = "python123"
tentativa = input("Digite a senha: ")
while tentativa != senhacorreta:
    if tentativa == "":
        print("Voce deve digitar a senha para ter acesso.")
        tentativa = input("Digite a senha: ")
    else:
        print("Acesso negado. Senha incorreta.")
    tentativa = input("Digite a senha: ")
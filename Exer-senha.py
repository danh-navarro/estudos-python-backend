senha_c = "python123"
input_senha = input("Digite a senha: ")
if input_senha == senha_c:
    print("Acesso permitido.") 
elif input_senha == "":
    print("Voce deve digitar a senha para ter acesso.")
else:
    print("Acesso negado. Senha incorreta.")

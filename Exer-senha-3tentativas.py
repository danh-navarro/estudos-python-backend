import msvcrt


senha = "python123"
acertou = False


def ler_senha():
    print("Digite a senha: ", end="", flush=True)
    caracteres = []

    while True:
        caractere = msvcrt.getwch()
        if caractere in ("\r", "\n"):
            print()
            return "".join(caracteres)
        if caractere == "\x03":
            raise KeyboardInterrupt
        if caractere == "\x08":
            if caracteres:
                caracteres.pop()
                print("\b \b", end="", flush=True)
        elif caractere.isprintable():
            caracteres.append(caractere)
            print("*", end="", flush=True)


for i in range(3):
    input_senha = ler_senha()
    if input_senha == senha:
        print("Acesso permitido.")
        acertou = True
        break
    elif input_senha == "":
        print("Voce deve digitar a senha para ter acesso.")
    else:
        print("Acesso negado. Senha incorreta.")
if not acertou:
    print("Você excedeu o número de tentativas.")
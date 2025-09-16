from random import randint

resposta = randint(0,100)
print("Você consegue advinhar um numero de 0 à 100?")

acertou = False
tentativas = 0

while not acertou:
    tentativa = int(input('Faça sua tentativa! ->'))
    tentativas += 1
    if tentativa == resposta:
        acertou = True
    else:
        if tentativa < resposta:
            print("A resposta é um numero maior. Tente novamente.")
        elif tentativa > resposta:
            print("A resposta é um numero menor. Tente novamente.")
print(f"Você acertou com {tentativas} tentativas. Parabéns!")

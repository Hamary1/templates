from random import randint

resposta = randint(0,100)
print("Você consegue advinhar um numero de 0 à 100 com 10 tentativas?")
print(resposta)

a = False
b = 10
c = False
jogo = True

while jogo == True:
    d = int(input('Faça sua tentativa! ->'))
    b -= 1
    if b < 1:
        c = True
        jogo = False
    if d == resposta:
        a = True
        jogo = False
    elif b == 0 and d == resposta:
        print("você terminou com sua ultima tentativa... Jogue novamente e tente o seu melhor.")
    if a == False:
        if d < resposta:
            if c == False:
                print("A resposta é um numero maior. Tente novamente.")
        elif d > resposta:
            if c == False:
                print("A resposta é um numero menor. Tente novamente.")
if c == False:
    if a == True:
        if b > 1:
            print(f"Você acertou com {b} tentativas sobrando. Parabéns!")
        elif b == 1:
            print("Você acertou com uma tentativa sobrando. Você pode melhorar ")
elif c == True:
    if a == False:
        print("Você é um merda que não tem o minimo de senso de quantidade e perdeu o jogo...")
if b == 0 and d == resposta:
    print("você terminou com sua ultima tentativa... Você é horrível... desista!")

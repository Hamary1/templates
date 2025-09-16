C = int(input("Capital = "))
i = 4 / 100
print(f"Taxa de juros fixa (BR) = {i*100}% ao mês")
t = int(input("Tempo (mês) = "))

J = C * i * t
M = J + C

print(f"o seu Juros a pagar vai ser de R${J}")
print(f"e o total a pagar será R${M}")

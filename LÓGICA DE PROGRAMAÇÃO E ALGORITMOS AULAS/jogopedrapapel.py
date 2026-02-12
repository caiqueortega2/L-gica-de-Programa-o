import random

def valida_int(pergunta, min, max):
    while True:
        try:
            x = int(input(pergunta))
            if x == 0 or (min <= x <= max):
                return x
        except:
            pass

def vencedor(jogador1, jogador2):
    global v1, v2, empate
    if jogador1 == jogador2:
        empate += 1
    elif (jogador1 == 1 and jogador2 == 3) or \
         (jogador1 == 2 and jogador2 == 1) or \
         (jogador1 == 3 and jogador2 == 2):
        v1 += 1
    else:
        v2 += 1

# Programa principal
print("JONENPO")
print("1 - Pedra")
print("2 - Papel")
print("3 - Tesoura")

jogadas = []
v1 = 0
v2 = 0
empate = 0

while True:
    j1 = valida_int("Escolha sua jogada (1-3) ou 0 para sair: ", 1, 3)
    if j1 == 0:
        break
    j2 = random.randint(1, 3)
    jogadas.append([j1, j2])
    vencedor(j1, j2)

print(f"\nVitórias do jogador: {v1}")
print(f"Vitórias do computador: {v2}")
print(f"Empates: {empate}")

jogos = []

for i in range(3):
    game = {}
    game["Nome"] = input("Qual o nome do jogo? ")
    game["Vídeogame"] = input("Qual o nome do vídeo game? ")
    game["Ano"] = input("Qual o ano de lançamento? ")
    jogos.append(game.copy())

print("-" * 20)
for jogo in jogos:
    for chave, valor in jogo.items():
        print(f"O campo {chave} tem o valor {valor}.")

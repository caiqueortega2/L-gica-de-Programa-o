import random
import tkinter as tk
from tkinter import messagebox

v1 = 0
v2 = 0
empate = 0

def jogar(escolha_jogador):
    global v1, v2, empate

    escolhas = {1: "Pedra", 2: "Papel", 3: "Tesoura"}
    j1 = escolha_jogador
    j2 = random.randint(1, 3)

    resultado = ""
    if j1 == j2:
        empate += 1
        resultado = "Empate!"
    elif (j1 == 1 and j2 == 3) or (j1 == 2 and j2 == 1) or (j1 == 3 and j2 == 2):
        v1 += 1
        resultado = "Você venceu!"
    else:
        v2 += 1
        resultado = "Computador venceu!"

    msg = f"Você jogou: {escolhas[j1]}\nComputador jogou: {escolhas[j2]}\n\n{resultado}"
    messagebox.showinfo("Resultado", msg)
    atualizar_placar()

def atualizar_placar():
    placar.config(text=f"Jogador: {v1}  |  Computador: {v2}  |  Empates: {empate}")

def sair():
    janela.destroy()

# Interface
janela = tk.Tk()
janela.title("JOKENPO")
janela.geometry("300x250")

titulo = tk.Label(janela, text="JONENPO", font=("Arial", 20))
titulo.pack(pady=10)

btn_pedra = tk.Button(janela, text="Pedra", width=15, command=lambda: jogar(1))
btn_pedra.pack(pady=5)

btn_papel = tk.Button(janela, text="Papel", width=15, command=lambda: jogar(2))
btn_papel.pack(pady=5)

btn_tesoura = tk.Button(janela, text="Tesoura", width=15, command=lambda: jogar(3))
btn_tesoura.pack(pady=5)

placar = tk.Label(janela, text="Jogador: 0  |  Computador: 0  |  Empates: 0")
placar.pack(pady=10)

btn_sair = tk.Button(janela, text="Sair", command=sair)
btn_sair.pack(pady=5)

janela.mainloop()

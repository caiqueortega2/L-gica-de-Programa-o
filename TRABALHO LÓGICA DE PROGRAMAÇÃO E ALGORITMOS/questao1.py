print("Bem-vindo à Loja do Caique Marim")

valor_unitario = float(input("Entre com o valor do produto: "))
quantidade = int(input("Entre com a quantidade do produto: "))

# Calcula o valor total sem desconto
valor_total_sem_desconto = valor_unitario * quantidade

# Verifica o desconto com base no valor total
if valor_total_sem_desconto < 2500:
    desconto = 0
elif valor_total_sem_desconto < 6000:
    desconto = 0.04  # 4%
elif valor_total_sem_desconto < 10000:
    desconto = 0.07  # 7%
else:
    desconto = 0.11  # 11%

# Calcula o valor com desconto
valor_com_desconto = valor_total_sem_desconto * (1 - desconto)

print(f"O valor SEM desconto é: R${valor_total_sem_desconto:.2f}")
print(f"O valor COM desconto é: R${valor_com_desconto:.2f}")

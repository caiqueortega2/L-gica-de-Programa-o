mercado = []

for i in range(2):
    nome = input("Digite o nome do item: ")
    quantidade = int(input("Digite a quantidade: "))
    valor_unitario = float(input("Digite o valor unitário: "))
    mercado.append([nome, quantidade, valor_unitario])

# Impressão da lista de compras
soma = 0
print('\nLista de compras:')
print('-' * 50)
print('Item | Quantidade | Valor Unitário | Total do Item')
print('-' * 50)

for item in mercado:
    total = item[1] * item[2]
    print(f'{item[0]} | {item[1]} | R${item[2]:.2f} | R${total:.2f}')
    soma += total

print('-' * 50)
print(f'Total a ser pago: R${soma:.2f}')

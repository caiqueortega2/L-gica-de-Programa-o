print("Bem-vindo à Loja do Caique Marim")

# Acumulador para somar os valores dos pedidos
total = 0

while True:
    sabor = input("Digite o sabor desejado (CP para Cupuaçu ou AC para Açaí): ").upper()

    # Verifica se o sabor é válido
    if sabor != "CP" and sabor != "AC":
        print("Sabor inválido. Tente novamente")
        continue  # volta para o início do loop

    # Solicita o tamanho do produto
    tamanho = input("Digite o tamanho desejado (P, M ou G): ").upper()

    # Verifica se o tamanho é válido
    if tamanho != "P" and tamanho != "M" and tamanho != "G":
        print("Tamanho inválido. Tente novamente")
        continue  # volta para o início do loop

    # Estrutura if aninhada para determinar o preço
    if sabor == "CP":  # Cupuaçu
        if tamanho == "P":
            preco = 9
        elif tamanho == "M":
            preco = 14
        else:  # tamanho G
            preco = 18
    elif sabor == "AC":  # Açaí
        if tamanho == "P":
            preco = 11
        elif tamanho == "M":
            preco = 16
        else:  # tamanho G
            preco = 20

    # Exibe o valor do item
    print(f"Você pediu um {sabor} tamanho {tamanho}. Valor: R${preco:.2f}")

    # Soma o valor ao total
    total += preco

    # Pergunta se o usuário quer pedir mais alguma coisa
    resposta = input("Deseja pedir mais alguma coisa? (S/N): ").upper()

    if resposta == "S":
        continue  # volta ao início do loop
    else:
        break  # sai do loop

# Exibe o valor total acumulado
print(f"Valor total a pagar: R${total:.2f}")

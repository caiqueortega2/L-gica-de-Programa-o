def func_maior(msg, *num):
    maior = num[0]  # começa com o primeiro número
    for i in num:
        if i > maior:
            maior = i
    print(msg, maior)

# programa principal
func_maior('Maior: ', 8, 6, 4, 78, 56, 12, 9)

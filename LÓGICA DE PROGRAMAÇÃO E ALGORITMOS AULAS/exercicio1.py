def valida_int(pergunta, min, max):
    while True:
        try:
            valor = int(input(pergunta))
            if valor < min or valor > max:
                print(f"Por favor, insira um valor entre {min} e {max}.")
            else:
                return valor
        except ValueError:
            print("Valor inválido! Digite um número inteiro.")

def fatorial(num):
    '''
    Função que calcula o fatorial de um número inteiro não negativo.
    O fatorial de um número n é o produto de todos os inteiros positivos
    menores ou iguais a n. O fatorial de 0 é definido como 1.
    Exemplo:
    fatorial(5) retorna 120, pois 5! = 5 * 4 * 3 * 2 * 1 = 120
    Parâmetros:
    num (int): Número inteiro não negativo para o qual se deseja calcular o fatorial.
    Retorna:
    int: O fatorial do número fornecido.
    '''
    fat = 1
    if num == 0:
        return fat
    # essa parte só executa caso num seja maior que zero
    for i in range(1, num + 1, 1):
        fat *= i
    return fat

# Chamando a função de validação e o cálculo do fatorial
x = valida_int("Digite um valor para calcular a fatorial: ", 0, 9999)
print(f'{x}! = {fatorial(x)}')


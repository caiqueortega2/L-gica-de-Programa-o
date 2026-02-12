def valida_int(pergunta, min, max):
  x = int(input(pergunta))
  while x < min or x > max:
    x = int(input(pergunta))
  return x
#Programa principal
x = valida_int('Digite um valor inteiro: ', 0, 100)
print(f'Você digitou {x}. Encerrando o programa...')
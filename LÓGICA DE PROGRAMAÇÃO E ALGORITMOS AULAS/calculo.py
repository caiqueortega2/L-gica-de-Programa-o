def valida_int(pergunta, min, max):
  x = int(input(pergunta))
  while ((x < min) or (x > max)):
    x = int(input(pergunta))
  return x
def soma_intervalo(inicio, fim):
  soma = 0
  i = inicio
  while i <= fim:
    soma += i
    i = i + 1
  return soma
#Programa principal
x = valida_int('Digite um valor inteiro e positivo: ' , 1, 99999)
y = valida_int('Digite um segundo valor inteiro e positivo: ' , 1, 99999)
print(f'Somatório entre {x} e {y} é {soma_intervalo(x, y)} .')
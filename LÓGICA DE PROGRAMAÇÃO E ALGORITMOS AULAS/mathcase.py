print("Escolha um produto: ")
print("1 - Maça")
print("2 - Banana")
print("3 - Laranja")
produto = int(input("Digite o número do produto: "))

match produto == 1:
    case 1:
      preco = 2.50
    case 2:
      preco = 1.50
    case 3:
      preco = 3.00

quantidade = int(input("Digite a quantidade: "))
if quantidade < 0:
    print("Quantidade invalida")
else:
    total = preco * quantidade
    print("O total a pagar é de: R$ %.2f " % total)

    



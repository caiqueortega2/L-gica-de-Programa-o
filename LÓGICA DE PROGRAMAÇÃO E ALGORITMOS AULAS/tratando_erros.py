while True:
    try:
        nome = input("Digite seu nome: ")
        ind = int(input("Digite um número: " ))
        print(nome,'\n', ind)
        break
    except ValueError:
        print("Valor inválido. Tente novamente.")
    except IndexError:
        print("índice inválido.Tente novamente. ")
    finally:
        print("Executando o bloco finally")

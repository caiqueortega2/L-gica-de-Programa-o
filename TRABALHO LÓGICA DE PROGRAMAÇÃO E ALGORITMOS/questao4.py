print("Bem-vindo ao sistema de gerenciamento de livros - Caique Marim")

# Lista de livros e id global
lista_livro = []
id_global = 0

# Função para cadastrar livro
def cadastrar_livro(id):
    nome = input("Informe o nome do livro: ")
    autor = input("Informe o autor do livro: ")
    editora = input("Informe a editora do livro: ")
    livro = {"id": id, "nome": nome, "autor": autor, "editora": editora}
    lista_livro.append(livro)  # Armazena o dicionário na lista

# Função para consultar livros
def consultar_livro():
    while True:
        print("\nConsultar Livro:")
        print("1. Consultar Todos")
        print("2. Consultar por Id")
        print("3. Consultar por Autor")
        print("4. Retornar ao menu")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            for livro in lista_livro:
                print(livro)

        elif opcao == "2":
            try:
                id_livro = int(input("Informe o id do livro: "))
                encontrado = False
                for livro in lista_livro:
                    if livro["id"] == id_livro:
                        print(livro)
                        encontrado = True
                        break
                if not encontrado:
                    print("Id não encontrado.")
            except:
                print("Entrada inválida.")

        elif opcao == "3":
            autor = input("Informe o nome do autor: ")
            encontrados = [livro for livro in lista_livro if livro["autor"].lower() == autor.lower()]
            if encontrados:
                for livro in encontrados:
                    print(livro)
            else:
                print("Autor não encontrado.")

        elif opcao == "4":
            break  # Retorna ao menu principal

        else:
            print("Opção inválida")  # Validação de opção

# Função para remover livro
def remover_livro():
    while True:
        try:
            id_remover = int(input("Informe o id do livro a remover: "))
            for livro in lista_livro:
                if livro["id"] == id_remover:
                    lista_livro.remove(livro)  # Remove da lista
                    print("Livro removido.")
                    return
            print("Id inválido")
        except:
            print("Entrada inválida.")

# Menu principal (fora de funções)
while True:
    print("\nMenu:")
    print("1. Cadastrar Livro")
    print("2. Consultar Livro")
    print("3. Remover Livro")
    print("4. Encerrar Programa")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        id_global += 1
        cadastrar_livro(id_global)

    elif opcao == "2":
        consultar_livro()

    elif opcao == "3":
        remover_livro()

    elif opcao == "4":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida")  # Validação de opção

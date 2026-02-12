print("Bem-vindo à Copiadora do Caique Marim")  

# Função para escolher o serviço
def escolha_servico():
    while True:
        print("Entre com o tipo de serviço desejado")
        print("DIG - Digitalização")
        print("ICO - Impressão Colorida")
        print("IPB - Impressão Preto e Branco")
        print("FOT - Fotocópia")
        servico = input(">>").upper()

        if servico == "DIG":
            return 1.10
        elif servico == "ICO":
            return 1.00
        elif servico == "IPB":
            return 0.40
        elif servico == "FOT":
            return 0.20
        else:
            print("Escolha inválida, entre com o tipo do serviço novamente")  

# Função para obter número de páginas com desconto
def num_pagina():
    while True:
        try:
            paginas = int(input("Entre com o número de páginas: "))
            if paginas >= 20000:
                print("Não aceitamos tantas páginas de uma vez.")  
            elif paginas < 20:
                return paginas
            elif paginas < 200:
                return paginas * 0.85
            elif paginas < 2000:
                return paginas * 0.80
            else:
                return paginas * 0.75
        except:
            print("Valor inválido. Digite um número inteiro.")  
# Função para escolher serviço extra
def servico_extra():
    while True:
        print("\nDeseja adicionar algum serviço?")
        print("1 - Encadernação Simples - R$ 15.00")
        print("2 - Encadernação Capa Dura - R$ 40.00")
        print("0 - Não desejo mais nada")
        escolha = input(">>")
        if escolha == "1":
            return 15.00
        elif escolha == "2":
            return 40.00
        elif escolha == "0":
            return 0.00
        else:
            print("Opção inválida. Escolha novamente.")  

# Parte principal do código (main)
valor_servico = escolha_servico()
quantidade_paginas = num_pagina()
valor_extra = servico_extra()

total = (valor_servico * quantidade_paginas) + valor_extra  
print(f"Total: R$ {total:.2f}")

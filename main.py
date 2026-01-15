print("💰 Bem-vindo ao Assistente Financeiro Virtual 💰")

while True:
    print("\nEscolha uma opção:")
    print("1 - O que é poupança?")
    print("2 - O que é investimento?")
    print("3 - Simular juros simples")
    print("4 - Simular empréstimo")
    print("5 - Sair")

    opcao = input("Digite o número da opção: ")

    if opcao == "1":
        print("\nPoupança é uma forma simples de guardar dinheiro e receber juros mensais.")

    elif opcao == "2":
        print("\nInvestimento é aplicar dinheiro esperando retorno futuro, assumindo diferentes níveis de risco.")

    elif opcao == "3":
        valor = float(input("Digite o valor inicial: "))
        juros = float(input("Digite a taxa de juros (%): "))
        tempo = int(input("Digite o tempo em meses: "))

        resultado = valor + (valor * (juros / 100) * tempo)
        print(f"\nValor final com juros simples: R$ {resultado:.2f}")

    elif opcao == "4":
        valor = float(input("Valor do empréstimo: "))
        parcelas = int(input("Número de parcelas: "))

        parcela = valor / parcelas
        print(f"\nValor aproximado de cada parcela: R$ {parcela:.2f}")

    elif opcao == "5":
        print("\nEncerrando o assistente. Obrigado!")
        break

    else:
        print("\nOpção inválida. Tente novamente.")

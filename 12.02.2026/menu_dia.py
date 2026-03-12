opcao = int(input("Digite um número de 1 a 7: "))

if opcao == 1:
    print("Segunda")
elif opcao == 2:
    print("Terça")
elif opcao == 3:
    print("Quarta")
elif opcao == 4:
    print("Quinta")
elif opcao == 5:
    print("Sexta")
elif opcao == 6 or opcao == 7:
    print("Fim de semana")
else:
    print("Dia inválido")
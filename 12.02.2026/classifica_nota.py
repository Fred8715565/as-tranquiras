nota = float(input("Digite uma nota de 0 a 10: "))

if nota >10 or nota < 0:
    print("Nota inválida")
elif nota >= 8:
    print("Ótimo")
elif nota >= 6:
    print("Bom")
elif nota >= 4:
    print("Regular")
else:
    print("Insuficiente")
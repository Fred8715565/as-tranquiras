valor = float(input("Digite o valor da compra: "))

print("Forma de pagamento:")
print("1 - Pix (5% desconto)")
print("2 - Crédito")
print("3 - Débito (3% desconto)")

forma = input("Escolha a forma de pagamento: ")

if forma == "1":
    desconto = valor * 0.05
    valor_final = valor - desconto
    print("Pagamento via Pix")
    print("Valor final: R$", valor_final)

elif forma == "2":
    print("Pagamento via Crédito")
    print("Valor final: R$", valor)

elif forma == "3":
    desconto = valor * 0.03
    valor_final = valor - desconto
    print("Pagamento via Débito")
    print("Valor final: R$", valor_final)

else:
    print("Forma de pagamento inválida")
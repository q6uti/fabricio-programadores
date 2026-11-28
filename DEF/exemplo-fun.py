def dolar_para_real(valor):
    return valor * 5

def real_para_dolar(valor):
    return valor / 5

valor = float(input("Digite o valor para converter: "))
menu = input("[1] - Converter para Real \n [2] - Converter real para dolar \n Opção desejada: ")

if menu == "1":
    print(dolar_para_real(valor))
elif menu == "2":
    print(real_para_dolar(valor))
else:
    print("Opção invalida")

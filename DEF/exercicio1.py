def piramide(valor):
    for i in range(1, valor+1):
        for j in range(1, i+1):
            print(i, end=" ")
        print("")

num = int(input("Digite um numero: "))
piramide(valor)

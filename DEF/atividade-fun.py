def somar(n1, n2):
    return n1 + n2

def subtrair(n1, n2):
    return n1 - n2

def multiplicar(n1, n2):
    return n1 * n2

def divisao(n1, n2):
    return n1 / n2

num1 = float(input("Digite o primeiro numero para calcular: "))
num2 = float(input("Digite o segundo numero para calcular: "))

opcao = input("Digite qual opção você deseja: \n [1] Somar \n [2] Subtrair \n [3] Multiplicar \n [4] Dividir \n Opção desejada: ")

if opcao == "1":
    print(somar(num1,num2))

elif opcao == "2":
    print(subtrair(num1,num2))


elif opcao == "3":
    print(multiplicar(num1,num2))

elif opcao == "4":
    print(divisao(num1,num2))

else:
    print("Opção invalida")

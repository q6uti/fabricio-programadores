# Faça um programa, com uma função que necessite de três argumentos, e que forneça a soma desses três argumentos.

def soma_test(a,b,c):
    return a + b + c

num1 = float(input("Digite o primeiro numero: "))
num2 = float(input("Digite o segundo numero: "))
num3 = float(input("Digite o terceiro numero: "))

resultado = soma_test(num1, num2, num3)
print(f"A soma é: {resultado}")

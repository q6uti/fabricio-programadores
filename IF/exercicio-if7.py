num1 = int(input("Digite seu numero: "))
num2 = int(input("Digite seu numero: "))
num3 = int(input("Digite seu numero: "))

if num1 > num2 and num1 > num3:
    print(f"O {num1} é o maior")
elif num2 > num1 and num2 > num3:
    print(f"O {num2} é o maior")
elif num3 > num1 and num3 > num2:
    print(num3)

if num1 < num2 and num3:
    print(num1)
elif num2 < num1 and num2 < num3:
    print(num2)
elif num3 < num1 and num3 < num1:
    print(num3)
    

num = int(input("Digite um numero: "))
cmc = int(input("Apartir de quanto deve começar: "))
multi = int(input("Quer multiplicar por quanto: "))

while cmc <= multi:
    print(f" {cmc} x {num} = {num * cmc}")
    cmc+=1

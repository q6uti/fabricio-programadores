num = int(input("Digite um numero: "))
cmc = int(input("Apartir de quanto deve começar: "))
multi = int(input("Quer multiplicar por quanto: "))
contadora = cmc

for i in range(cmc, multi+1):
    print(f" {i} X {num} = {contadora * num}")
    cmc+=1

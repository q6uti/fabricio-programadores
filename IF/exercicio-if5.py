
nota1 = float(input("Informe sua nota: "))
nota2 = float(input("Informe sua outra nota: "))

media = (nota1 + nota2) /2

if media == 10:
    print(f"Aprovado com Distinção {media}")
elif media >= 7:
    print("Aprovado")
else:
    print("Reprovado")

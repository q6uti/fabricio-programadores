turno = input("Digite o seu turno: \n (M - Matutino / V - Vespertino / N - Noturno) \n Insira: ").upper()

if turno == "M":
    print("Bom dia!")
elif turno == "V":
    print("Boa tarde!")
elif turno == "N":
    print("Boa noite!")
else:
    print("Opção invalida")

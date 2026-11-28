# Faça um Programa que verifique se uma letra digitada é "F" ou "M". Conforme a letra escrever: F - Feminino, M - Masculino, Sexo Inválido.

genero = input("Informe seu genero: \n F - Feminino M - Masculino \n Digite: ").upper()

if genero == "F":
    print("Seu genero é feminino")
elif genero == "M":
    print("Seu genero é masculino")
else:
    print("Sexo inválido.")

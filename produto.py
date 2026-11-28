nome_produto = input("Digite o nome do produto: ")
preco = float(input("Digite o preço do produto: "))
desconto = float(input("Digite quanto deseja de desconto: "))
valor_desconto = preco * desconto/100
preco_final = preco - valor_desconto
print("-----------------------------------------------------------------------------------------------------------")
print(f"Produto: {nome_produto} - Preço final: R$ {preco_final}")
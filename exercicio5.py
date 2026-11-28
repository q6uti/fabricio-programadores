# Faça um programa com uma função chamada somaImposto. A função possui dois parâmetros formais: taxaImposto, 
# que é a quantia de imposto sobre vendas expressa em porcentagem e custo, que é o custo de um item antes do imposto.
# A função “altera” o valor de custo para incluir o imposto sobre vendas.

def somaImposto(taxaImposto, custo):
    valor_com_imposto = custo + (custo * taxaImposto / 100)
    return valor_com_imposto

taxa = float(input("Digite a taxa de imposto: "))
preco = float(input("Digite o custo do item: "))

resultado = somaImposto(taxa, preco)
print(f"Valor final com imposto é: R$ {resultado}")

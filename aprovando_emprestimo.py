# Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa.
# Pergunte o valor da casa, o salário do comprador e em quantos anos ele vai pagar.
# A prestação mensal não pode exceder 30% do salário ou então o empréstimo será negado.

print("=" * 15)
print("EMPRESTIMO BANCÁRIO")
print("=" * 15)

valor_casa = float(input("Informe o valor da casa: R$"))
salario = float(input("Informe o valor do seu salário: R$"))
anos_pagamento = int(input("Informe quantos anos de financiamento: "))
prestacao = valor_casa / (anos_pagamento * 12)
minimo = salario * 30 / 100

if prestacao <= minimo:
    print("Emprestimo pode ser CONCEDIDO!")
else:
    print("Empréstimo NEGADO")

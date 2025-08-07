# Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal e condição de pagamento:
# – à vista dinheiro/cheque: 10% de desconto
# – à vista no cartão: 5% de desconto
# – em até 2x no cartão: preço formal
# – 3x ou mais no cartão: 20% de juros

valor_produto = float(input("Informe o valor do produto: R$"))
dinheiro_cheque = valor_produto - ((valor_produto * 10) / 100)  # desconto 10%
avista_cartao = valor_produto - ((valor_produto * 5) / 100)  # desconto 5%
parcelado_2x = valor_produto  # sem desconto
parcelado_3x = valor_produto + ((valor_produto * 20) / 100)  # juros 20%

print("-=" * 20)
print("GERENCIADOR DE PAGAMENTOS")
print("-=" * 20)
print(
    "1. à vista dinheiro/cheque"
    "\n2. à vista no cartão"
    "\n3. em até 2x no cartão"
    "\n4. 3x ou mais no cartão")

condicao = input("Escolha uma condição de pagamento: ")

if condicao == "1":
    print(
        f"de R${valor_produto:.2f} fica por R${dinheiro_cheque:.2f} com 10% de desconto.")
elif condicao == "2":
    print(
        f"de R${valor_produto:.2f} fica por R${avista_cartao:.2f} com 5% de desconto.")
elif condicao == "3":
    print(
        f"de R${valor_produto:.2f} fica por R${parcelado_2x:.2f} parcelando em até 2x sem juros")
elif condicao == "4":
    print(
        f"de R${valor_produto:.2f} fica por R${parcelado_3x:.2f} parcelando em até 3x com 20% de juros")
else:
    print("Opção inválida. Tente novamente")

# Refaça o DESAFIO 35 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo será formado:
# – EQUILÁTERO: todos os lados iguais
# – ISÓSCELES: dois lados iguais, um diferente
# – ESCALENO: todos os lados diferentes

l1 = float(input("Digite o tamanho do primeiro lado do triângulo: "))
l2 = float(input("Digite o tamanho do segundo lado do triângulo: "))
l3 = float(input("Digite o tamanho do terceiro lado do triângulo: "))

if l1 < l2 + l3 and l2 < l1 + l3 and l3 < l1 + l2:  # verifica se é foram um triângulo
    if l1 == l2 == l3:
        tipo = "EQUILÁTERO"
    elif l1 != l2 != l3 != l1:
        tipo = "ESCALENO"
    else:
        tipo = "ISÓSCELES"
    print(f"É um triângulo {tipo}.")
else:
    print("Os lados fornecidos NÃO formam um triângulo.")

print(f"É um triângulo {tipo}")

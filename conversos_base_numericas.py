# Escreva um programa em Python que leia um número inteiro qualquer e peça para o usuário
# escolher qual será a base de conversão: 1 para binário, 2 para octal e 3 para hexadecimal.
import math


while True:
    numero = int(input("\nDigite um número inteiro: "))
    binario = bin(numero)
    octal = oct(numero)
    hexa = hex(numero)

    print("-=" * 10)
    print("CONVERSÃO")
    print("-=" * 10)
    print("1. Binário")
    print("2. Octal")
    print("3. Hexadecimal")
    print("0. Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print(f"O número {numero} convertido em binário fica: {binario}\n")
    elif opcao == "2":
        print(f"O número {numero} convertido em octal fica: {octal}\n")
    elif opcao == "3":
        print(f"O número {numero} convertido em hexadecimal fica: {hexa}\n")
    elif opcao == "0":
        break
    else:
        print("\Digite uma opcao válida.")

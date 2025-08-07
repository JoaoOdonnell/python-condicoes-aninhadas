# Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com a sua idade,
# se ele ainda vai se alistar ao serviço militar, se é a hora exata de se alistar ou se já passou
# do tempo do alistamento. Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.

from datetime import date

ano_nasc = int(input("Digite o ano do seu nascimento: "))
ano_atual = date.today().year  # pega o ano atual
idade = ano_atual - ano_nasc

if idade == 18:
    print("Você está na idade exata para o alistamento militar!")
elif idade < 18:
    prazo = 18 - idade
    print(
        f"Você ainda não está na idade do alistamento militar, faltam {prazo} anos.")

elif idade > 18:
    prazo = idade - 18
    print(
        f"Você já passou da idade do alistamento militar! passaram-se {prazo} anos.")

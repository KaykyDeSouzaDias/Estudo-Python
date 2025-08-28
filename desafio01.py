"""
Faça um programa que peça ao usuário para digitar um número inteiro,
informe se este número é par ou ímpar. Caso o usuário não digite um número
inteiro, informe que não é um número inteiro.
"""

inteiro = input("Digite um número: ")

try:
    num_inteiro = int(inteiro)

    if num_inteiro % 2 == 0:
        print("O número é par")
    elif num_inteiro % 3 == 0:
        print("O número é ímpar")
    else:
        print("O número é primo")
except:
    print("Isso não é um número inteiro")

"""
Faça um programa que pergunte a hora ao usuário e, baseando-se no horário 
descrito, exiba a saudação apropriada. Ex. 
Bom dia 0-11, Boa tarde 12-17 e Boa noite 18-23.
"""

hora = input("Digite a hora atual: ")

try:
    hora_digitada = int(hora)

    if 0 < hora <= 11:
        print(f"Bom dia, são {hora} horas da manhã")
    elif 12 < hora <= 17:
        print(f"Boa tarde, são {hora} horas da tarde")
    elif 17 < hora <= 23:
        print(f"Boa noite, são {hora} horas da noite")
    elif hora == 12:
        print(f"Boa tarde, é meio-dia")
    elif hora == 0:
        print(f"Boa noite, é meia-noite")
except:
    print("Hora inválida!")

"""
Faça um programa que peça o primeiro nome do usuário. Se o nome tiver 4 letras ou 
menos escreva "Seu nome é curto"; se tiver entre 5 e 6 letras, escreva 
"Seu nome é normal"; maior que 6 escreva "Seu nome é muito grande". 
"""

nome = input("Digite seu primeiro nome: ")

try:
    if float(nome):
        print("Nome inválido!")
except Exception as e:
    try:
        nome_digitado = str(nome)
        nome_length = len(nome_digitado)

        if nome_length <= 4:
            print("Seu nome é curto")
        elif 5 <= nome_length <= 6:
            print("Seu nome é normal")
        elif nome_length > 6:
            print("Seu nome é muito grande")
    except Exception as e:
        """"""

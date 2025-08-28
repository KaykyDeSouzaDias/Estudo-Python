"""
Calculo do primeiro dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF
multiplicando cada um dos valores por uma
contagem regressiva começando de 10

Ex.:  746.824.890-70 (746824890)
   10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0
   70  36 48 56 12 20 32 27 0

Somar todos os resultados:
70+36+48+56+12+20+32+27+0 = 301
Multiplicar o resultado anterior por 10
301 * 10 = 3010
Obter o resto da divisão da conta anterior por 11
3010 % 11 = 7
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta

O primeiro dígito do CPF é 7
"""

cpf = input("Digite o seu CPF: ").replace(".", "").replace("-", "")

cpf_primeiros_digitos = cpf[:9]
soma_primeiros_digitos = 0
multiplicador = 10

for item in cpf_primeiros_digitos:
    soma_primeiros_digitos += int(item) * multiplicador
    multiplicador -= 1

primeiro_digito = (soma_primeiros_digitos * 10) % 11

if primeiro_digito > 9:
    print("O primeiro digito é 0")
else:
    print(f"O primeiro digito é {primeiro_digito}")

cpf_sem_ultimo_digito = cpf[:10]
soma_segundo_digito = 0
multiplicador_segundo_digito = 11

for item in cpf_sem_ultimo_digito:
    soma_segundo_digito += int(item) * multiplicador_segundo_digito
    multiplicador_segundo_digito -= 1

segundo_digito = (soma_segundo_digito * 10) % 11

if segundo_digito > 9:
    print("O segundo digito é 0")
else:
    print(f"O segundo digito é {segundo_digito}")

cpf_do_somatorio = f"{cpf_primeiros_digitos}{primeiro_digito}{segundo_digito}"

if cpf == cpf_do_somatorio:
    print("cpf valido")
else:
    print("cpf invalido")

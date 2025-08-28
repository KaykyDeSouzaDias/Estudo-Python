nome = input('Chama ae patrão: ')
altura = input('Informa a altura ae: ')
peso = input('Pesin: ')

imc = float(peso)/(float(altura) * float(altura))

if (not imc):
    print("")

print(f'O manin {nome} ta com {altura} e pesa {peso}. O IMC do {nome} tem que ser: {imc:.2f}')
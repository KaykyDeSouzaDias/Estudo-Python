frase = "Kayky dias, o mais pica do python"

i = 0
maior_quantidade = 0
letra_mais_repetida = None

while i < len(frase):
    letra_atual = frase[i].lower()
    contagem = frase.lower().count(letra_atual)

    if letra_atual == " " or letra_atual == ",":
        i += 1
        continue

    if contagem > maior_quantidade:
        maior_quantidade = contagem
        letra_mais_repetida = letra_atual

    i += 1

print(
    f'A letra que mais se repete é a "{letra_mais_repetida}". Se repete {maior_quantidade} vezes'
)

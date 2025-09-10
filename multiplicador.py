tamanho = input("Digite o range da multiplicação: ")
tamanho_formatado = range(int(tamanho) + 1)


def multiplicador():
    resultado = 1
    for valor in tamanho_formatado:
        if valor > 0:
            resultado *= valor

    return resultado


def primo_separator():
    resultado = []
    for valor in tamanho_formatado:
        if valor > 0:
            validator = primo_validator(valor)
            if valor > 1 and validator.count(False) <= 0:
                resultado.append(valor)

    return resultado


def primo_validator(valor: int):
    validacoes = []
    for primo in tamanho_formatado:
        if primo > 0:
            if (valor % primo) == 0:
                if valor == primo or primo == 1:
                    validacoes.append(True)
                else:
                    validacoes.append(False)
            else:
                validacoes.append(True)

    return validacoes


print(multiplicador())
print(primo_separator())

linhas = range(5)
colunas = range(20)

matriz_str = ""

for coluna in colunas:
    coluna_binaria = ""

    if coluna % 2 == 0:
        coluna_binaria = 0
    else:
        coluna_binaria = 1

    if matriz_str != "":
        matriz_str = f"{matriz_str} {coluna_binaria}"
    else:
        matriz_str = f"{coluna_binaria}"

for linha in linhas:
    print(matriz_str)

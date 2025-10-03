# Exercícios
# Crie funções que duplicam, triplicam e quadruplicam
# o número recebido como parâmetro.

def multiply(multiplier):
    def byAny(value):
        return value * multiplier
    return byAny

value = input("What is the number: ")
formatted_value = int(value)
multiplier = input("What is the multiplier: ")
formatted_multiplier = int(multiplier)

result = multiply(formatted_multiplier)

print(result(formatted_value))
print(result(100))
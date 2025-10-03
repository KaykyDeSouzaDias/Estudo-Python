"""
Exercício
Crie uma função que encontra o primeiro duplicado considerando o segundo
número como a duplicação. Retorne a duplicação considerada.
Requisitos:
    A ordem do número duplicado é considerada a partir da segunda
    ocorrência do número, ou seja, o número duplicado em si.
    Exemplo:
        [1, 2, 3, ->3<-, 2, 1] -> 1, 2 e 3 são duplicados (retorne 3)
        [1, 2, 3, 4, 5, 6] -> Retorne -1 (não tem duplicados)
        [1, 4, 9, 8, ->9<-, 4, 8] (retorne 9)
    Se não encontrar duplicados na lista, retorne -1
"""
list_list = [
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    [9, 1, 8, 9, 9, 7, 2, 1, 6, 8],
    [1, 3, 2, 2, 8, 6, 5, 9, 6, 7],
    [3, 8, 2, 8, 6, 7, 7, 3, 1, 9],
    [4, 8, 8, 8, 5, 1, 10, 3, 1, 7],
    [1, 3, 7, 2, 2, 1, 5, 1, 9, 9],
    [10, 2, 2, 1, 3, 5, 10, 5, 10, 1],
    [1, 6, 1, 5, 1, 1, 1, 4, 7, 3],
    [1, 3, 7, 1, 10, 5, 9, 2, 5, 7],
    [4, 7, 6, 5, 2, 9, 2, 1, 2, 1],
    [5, 3, 1, 8, 5, 7, 1, 8, 8, 7],
    [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
]

def find_first_duplicated(number_list):
    checked_number = set()
    duplicated_number = -1
    
    for number in number_list:
        if number in checked_number:
            duplicated_number = number
            break
        
        checked_number.add(number)
    
    return duplicated_number

for list in list_list:
    print(list, find_first_duplicated(list))

# FIRST SOLUTION FOR THE PROBLEM

# final_not_duplicated = []
# final_duplicated = []

# for number_list in list_list:
#     not_duplicated = []
#     duplicated = []
    
#     for number in number_list:
#         if number in not_duplicated:
#             duplicated.append(number)
#         else:
#             not_duplicated.append(number)
    
#     final_not_duplicated.append(not_duplicated)
#     final_duplicated.append(duplicated)

# for duplicated in final_duplicated:
#     if len(duplicated) <= 0:
#         print("Doesn't exist duplicated values")
#     else:
#         print("The first duplicated value: ", duplicated[0])
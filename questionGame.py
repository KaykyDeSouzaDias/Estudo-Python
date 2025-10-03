# Exercício - sistema de perguntas e respostas


questions = [
    {
        'Question': 'How much is 2 + 2?',
        'Options': ['1', '3', '4', '5'],
        'Answer': '4',
    },
    {
        'Question': 'How much is 5 x 5?',
        'Options': ['25', '55', '10', '51'],
        'Answer': '25',
    },
    {
        'Question': 'How much is 10 / 2?',
        'Options': ['4', '5', '2', '1'],
        'Answer': '5',
    },
]
correct_quantity = 0

def answerChecker(answer):
    if answer is not None:
        if str(answer) == question['Answer']:
            return True
        elif answer >= 0 and answer < options_quantity:
            if options[answer] == question['Answer']:
                return True

for question in questions:
    keys = list(question.keys())
    options = question['Options']
    
    print(f'{keys[0]}: {question["Question"]}')
    print(f'{keys[1]}:')
    for (index, option) in enumerate(options):
        print(f'{index}) {option}')
        
    selection = input("Select an option: ")
    
    selected_number = None
    isCorrect = False
    options_quantity = len(options)
    
    if selection.isdigit():
        selected_number = int(selection)
        
    isCorrect = answerChecker(selected_number)
     
    if isCorrect:
        correct_quantity += 1
        print("Answer correct!")
    else:
        print("Answer incorrect!")

print(f"Final result: {correct_quantity}/{len(questions)} correct answers")
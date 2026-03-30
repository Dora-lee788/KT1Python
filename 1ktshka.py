print('ЧЕГО СКАЗАТЬ-ТО ХОТЕЛ, МИЛОК?!')

slovo = 0

while slovo < 3:
    user_input = input()
    
    if user_input == user_input.upper():
        if user_input == 'ПОКА!':
            slovo = slovo + 1
        
        import random
        year_number = random.randint(1930, 1950)
        print('НЕТ, НИ РАЗУ С ' + str(year_number) + ' ГОДА!')
        
        if user_input != 'ПОКА!':
            slovo = 0
    else:
        print('АСЬ?! ГОВОРИ ГРОМЧЕ, ВНУЧЕК!')
        slovo = 0
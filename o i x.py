plansza = [
    ['___', '___', '___'],
    ['___', '___', '___'],
    ['___', '___', '___'],
]

gracz1 = input('Podaj imie dla gracza 1: ').capitalize()
gracz2 = input('Podaj imie dla gracza 2: ').capitalize()    


mozliwosci = ['a1', 'a2', 'a3', 'b1', 'b2', 'b3', 'c1', 'c2', 'c3']
wynik = True
while wynik:
    ruch1 = input(f'{gracz1} prosze podaj miejsce w ktore mam wpisac X: ').lower()
    if ruch1 in mozliwosci:
        if ruch1 == 'a1':
            if '0' not in plansza[0][0]:
                plansza[0][0] = 'X'
            else:
                print('nie mozesz tutaj wpisac X, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch1 == 'a2':
            if '0' not in plansza[0][1]:
                plansza[0][1] = 'X'
            else:
                print('nie mozesz tutaj wpisac X, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch1 == 'a3':
            if '0' not in plansza[0][2]:
                plansza[0][2] = 'X'
            else:
                print('nie mozesz tutaj wpisac X, twoj ruch przepada')
            for i in plansza:
                print(i)
        
        elif ruch1 == 'b1':
            if '0' not in plansza[1][0]:
                plansza[1][0] = 'X'
            else:
                print('nie mozesz tutaj wpisac X, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch1 == 'b2':
            if '0' not in plansza[1][1]:
                plansza[1][1] = 'X'
            else:
                print('nie mozesz tutaj wpisac X, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch1 == 'b3':
            if '0' not in plansza[1][2]:
                plansza[1][2] = 'X'
            else:
                print('nie mozesz tutaj wpisac X, twoj ruch przepada')
            for i in plansza:
                print(i)

        elif ruch1 == 'c1':
            if '0' not in plansza[2][0]:
                plansza[2][0] = 'X'
            else:
                print('nie mozesz tutaj wpisac X, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch1 == 'c2':
            if '0' not in plansza[2][1]:
                plansza[2][1] = 'X'
            else:
                print('nie mozesz tutaj wpisac X, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch1 == 'c3':
            if '0' not in plansza[2][2]:
                plansza[2][2] = 'X'
            else:
                print('nie mozesz tutaj wpisac X, twoj ruch przepada')
            for i in plansza:
                print(i)
    else:
        print(f'{gracz1}, niestety takie pole nie znajduje sie na naszej planszy. twoj ruch przepada')

    ruch2 = input(f'{gracz2} prosze podaj miejsce w ktore mam wpisac 0: ').lower()
    if ruch2 in mozliwosci:
        if ruch2 == 'a1':
            if 'X' not in plansza[0][0]:
                plansza[0][0] = '0'
            else:
                print('nie mozesz tutaj wpisac 0, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch2 == 'a2':
            if 'X' not in plansza[0][1]:
                plansza[0][1] = '0'
            else:
                print('nie mozesz tutaj wpisac 0, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch2 == 'a3':
            if 'X' not in plansza[0][2]:
                plansza[0][2] = '0'
            else:
                print('nie mozesz tutaj wpisac 0, twoj ruch przepada')
            for i in plansza:
                print(i)
        
        elif ruch2 == 'b1':
            if 'X' not in plansza[1][0]:
                plansza[1][0] = '0'
            else:
                print('nie mozesz tutaj wpisac 0, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch2 == 'b2':
            if 'X' not in plansza[1][1]:
                plansza[1][1] = '0'
            else:
                print('nie mozesz tutaj wpisac 0, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch2 == 'b3':
            if 'X' not in plansza[1][2]:
                plansza[1][2] = '0'
            else:
                print('nie mozesz tutaj wpisac 0, twoj ruch przepada')
            for i in plansza:
                print(i)

        elif ruch2 == 'c1':
            if 'X' not in plansza[2][0]:
                plansza[2][0] = '0'
            else:
                print('nie mozesz tutaj wpisac 0, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch2 == 'c2':
            if 'X' not in plansza[2][1]:
                plansza[2][1] = '0'
            else:
                print('nie mozesz tutaj wpisac 0, twoj ruch przepada')
            for i in plansza:
                print(i)
        elif ruch2 == 'c3':
            if 'X' not in plansza[2][2]:
                plansza[2][2] = '0'
            else:
                print('nie mozesz tutaj wpisac 0, twoj ruch przepada')
            for i in plansza:
                print(i)
    else:
        print(f'{gracz2}, niestety takie pole nie znajduje sie na naszej planszy. twoj ruch przepada')

    if (plansza[0][0] == plansza[0][1] == plansza[0][2] == 'X' or  # Pierwszy wiersz
    plansza[1][0] == plansza[1][1] == plansza[1][2] == 'X' or  # Drugi wiersz
    plansza[2][0] == plansza[2][1] == plansza[2][2] == 'X' or  # Trzeci wiersz

    plansza[0][0] == plansza[1][0] == plansza[2][0] == 'X' or  # Pierwsza kolumna
    plansza[0][1] == plansza[1][1] == plansza[2][1] == 'X' or  # Druga kolumna
    plansza[0][2] == plansza[1][2] == plansza[2][2] == 'X' or  # Trzecia kolumna

    plansza[0][0] == plansza[1][1] == plansza[2][2] == 'X' or  # Przekątna od lewego górnego do prawego dolnego
    plansza[0][2] == plansza[1][1] == plansza[2][0] == 'X'):   # Przekątna od prawego górnego do lewego dolnego
        print(f'WOOOOooooHooOO wygrales pojedynek z {gracz2}')
        wynik = False

    elif (plansza[0][0] == plansza[0][1] == plansza[0][2] == '0' or  # Pierwszy wiersz
      plansza[1][0] == plansza[1][1] == plansza[1][2] == '0' or  # Drugi wiersz
      plansza[2][0] == plansza[2][1] == plansza[2][2] == '0' or  # Trzeci wiersz

      plansza[0][0] == plansza[1][0] == plansza[2][0] == '0' or  # Pierwsza kolumna
      plansza[0][1] == plansza[1][1] == plansza[2][1] == '0' or  # Druga kolumna
      plansza[0][2] == plansza[1][2] == plansza[2][2] == '0' or  # Trzecia kolumna

      plansza[0][0] == plansza[1][1] == plansza[2][2] == '0' or  # Przekątna od lewego górnego do prawego dolnego
      plansza[0][2] == plansza[1][1] == plansza[2][0] == '0'):   # Przekątna od prawego górnego do lewego dolnego
        print(f'WOOOOooooHooOO wygrales pojedynek z {gracz1}')
        wynik = False
    
    if '___' not in plansza[0] and '___' not in plansza[1] and '___' not in plansza[2]:
        print('remis fujary')
        wynik = False
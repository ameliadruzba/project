from rich.console import Console
console = Console()

import math

wydatki = {
    'jedzenie': [50, 9.81],
    'dom' : [4000]
}



def dodawanie_ceny_do_istniejacej_kategorii():
    kategoria = input('Podaj kategorię do jaką chcesz dodać:').lower()
    if kategoria in wydatki:
        kwota = int(input('Podaj kwotę:'))
        wydatki[kategoria].append(kwota)
    elif kategoria not in wydatki:
        pytanie = console.input(f'[red]Podana kategoria nie znajduje się na liście.\n[white]Czy chcesz dodać {kategoria} do listy?').lower()
        if pytanie == 'tak':
            cena = int(input('Podaj kwotę: '))
            wydatki[kategoria] = [cena]
        elif pytanie == 'nie':
            print('okkk')
    elif kategoria not in wydatki:
        pytanie = console.input(f'[red]Podana kategoria nie znajduje się na liście.\n[white]Czy chcesz dodać {kategoria} do listy?').lower()
        if pytanie == 'tak':
            cena = int(input('Podaj kwotę: '))
            wydatki[kategoria] = [cena]
        elif pytanie == 'nie':
            print('okkk')

def wyswietlanie():
    for i, (kategoria, cena) in enumerate(wydatki.items(), start = 1):
        print(f'{kategoria}: {cena}')
    input()

def podsumowanie():
    cos = []
    for i, (kategoria, cena) in enumerate(wydatki.items(), start = 1):
        suma = sum(wydatki[kategoria])
        console.print(f'[blue]{kategoria} [yellow]---> [blue][bold]{suma}')
        cos.append(suma)
    podsumowanie = math.ceil(sum(cos))
    print(f'= {podsumowanie}')
    input()

def budzet():
    budzett = []
    suma_wydatkow= []
    pytanie = int(input('Jaki masz budzet? '))
    budzett.append(pytanie)
    for kategoria, cena in wydatki.items():
        suma = sum(wydatki[kategoria])
        suma_wydatkow.append(suma)
    zliczenie = math.ceil(sum(suma_wydatkow))
    finisz = pytanie - zliczenie
    if finisz > 0:
        console.print(f'{pytanie}-{zliczenie}=[green]{finisz}')
    elif finisz <= 0:
        console.print(f'{pytanie}-{zliczenie}=[red]{finisz}')
    input()


while True:
    print('--- Kalkulator wydatków ---')
    console.print('[cyan]1. Budzet\n[yellow]2. Dodaj wydatek\n[cyan]3. Pokaz listę wydatków\n[yellow]4. Pokaz podsumowanie\n[cyan]5. Koniec')
    pytanie = int(input('Wybier opcję: '))
    if pytanie == 1:
        budzet()
    elif pytanie == 2:
        dodawanie_ceny_do_istniejacej_kategorii()
    elif pytanie == 3:
        wyswietlanie()
    elif pytanie == 4:
        podsumowanie()
    else:
        break


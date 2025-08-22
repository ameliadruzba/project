import random

from rich.console import Console
console = Console()


zwierzeta = ["słoń", "tygrys", "delfin", "zyrafa", "koliber", "kangur", "panda", "wilk", "rekin", "łabędź"]

jedzenie = ["pomidor", "makaron", "truskawka", "pizza", "pierogi", "hamburger", "chleb", "lody", "banan", "kiełbasa"]

kraje = ["polska", "japonia", "brazylia", "norwegia", "australia", "hiszpania", "kanada", "indie", "rosja", "egipt"]

sporty = ["piłka nożna", "koszykówka", "tenis", "siatkówka", "szermierka", "hokej", "rugby", "golf", "łucznictwo", "boks"]

filmy_seriale = ["avengers", "shrek", "titanik", "harry potter", "gra o tron", "matrix", "władca pierścieni", "wiedźmin", "minionki", "król lew"]

etapy_wisielca = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]

kategorie = ['zwierzeta', 'jedzenie', 'kraje', 'sporty', 'filmy_seriale']

console.print('---->[bold][on cyan]Zagrajmy w wisielca![white]<----')
print(etapy_wisielca[0])

wylosowana_kategoria = random.choice(kategorie)

if wylosowana_kategoria == 'zwierzeta':
    slowo = random.choice(zwierzeta)
elif wylosowana_kategoria == 'jedzenie':
    slowo = random.choice(jedzenie)
elif wylosowana_kategoria == 'kraje':
    slowo = random.choice(kraje)
elif wylosowana_kategoria == 'sporty':
    slowo = random.choice(sporty)
elif wylosowana_kategoria == 'filmy_seriale':
    slowo = random.choice(filmy_seriale)

podloga = ['_'] * len(slowo)
print(slowo)
bledy = 0
while True:
    console.print(f'Wylosowana kategoria to: [yellow]{wylosowana_kategoria}')
    literka = input('Podaj literę: ').lower()
    if literka in slowo:
        for liczba, wartosc in enumerate(slowo):
            if wartosc == literka:
                podloga[liczba] = literka
        print(' '.join(podloga))
    elif literka not in slowo:
        bledy = bledy + 1
        print(etapy_wisielca[bledy])
        console.print(f'[bold][red]Uwazaj to twój {bledy}/6!')
        if bledy == 6:
            console.print('[on red]Koniec gry, przegrałeś')
            break 
    if ''.join(podloga) == slowo:
        console.print('[on green]Woo wygrałeś')
        break
        
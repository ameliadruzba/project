import random
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
ilosc_elementow = len(lista)

losowanko = random.randint(1, 50)

print(f'w tej rundzie muszisz trafic stowrzyc liste ktora bedzie miala {losowanko} elementow, startujesz z pewnej ilosc juz wygenerowanych cyfr, wiecej ci nie powiem, zaczynajmy.')
print('')

#dodawanie do listy
def dodawanie():
    ile_liczb = int(input('podaj ile liczb chcesz dodac do swojej bazy: '))
    for i in range(ile_liczb):
        wartosc = int(input(f'podaj wartość {i + 1} liczby: '))
        lista.append(wartosc)
    print(f'tyle masz liczb wlasnie w swojej bazie: ??')
    zapytanie = input('czy chcesz ujawnic ilosc swoich liczb, jezeli tak - twoja gra sie zakonczy, jezeli nie to gramy dalej ')
    if zapytanie == 'tak':
        print(f'aktualnie posiadasz {len(lista)} elementow. do wygranej roznilo cie = {len(lista) - losowanko}')
    if zapytanie == 'nie':
        print(f'okej, to gramy dalej')
        
#usuwanie z listy:
def usuwanie():
    ile_liczb = int(input('podaj ile liczb chcesz usunac ze swojej bazy: '))
    for i in range(ile_liczb):
        wartosc = int(input(f'podaj wartość {i + 1} liczby jaka chcesz usunac: '))
        if wartosc in lista:
            lista.remove(wartosc)
    print(f'tyle masz liczb wlasnie w swojej bazie: ??')
    zapytanie = input('czy chcesz ujawnic ilosc swoich liczb, jezeli tak - twoja gra sie zakonczy, jezeli nie to gramy dalej ')
    if zapytanie == 'tak':
        print(f'aktualnie posiadasz {len(lista)} elementow. od wygranej roznilo cie = {len(lista) - losowanko}')
    if zapytanie == 'nie':
        print(f'okej, to gramy dalej')

while True:
    operacja = input('jaka operacje chcesz wykonac? ')
    if operacja == 'dodawanie':
        dodawanie()
    elif operacja == 'usuwanie':
        usuwanie()
    elif operacja == 'koniec':
        print('ok to pa')
        break
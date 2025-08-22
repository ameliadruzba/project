print('Hej! pomogę ci w obliczeniach. Powiedz mi jaki typ działania chcesz wykonać: dodawanie, odejmowanie, mnozenie, dzielenie, potęgowanie, obliczanie delty')
print('')
typ = input('w czym moge ci pomoc?: ')

import math

def rergula():
    zbior_liczb = []
    ilosc_liczb = int(input('podaj ilość liczb na jakich chcesz wykonać działanie: '))
    for i in range(ilosc_liczb):
        wartosc_liczby = int(input(f'podaj {i + 1} liczbę: '))
        zbior_liczb.append(wartosc_liczby)
        print('+'.join(str(i) for i in zbior_liczb))

if typ == 'dodawanie':
    zbior_liczb = []
    ilosc_liczb = int(input('podaj ilość liczb na jakich chcesz wykonać działanie: '))
    for i in range(ilosc_liczb):
        wartosc_liczby = int(input(f'podaj {i + 1} liczbę: '))
        zbior_liczb.append(wartosc_liczby)
        suma = sum(zbior_liczb)
    print('+'.join(str(i) for i in zbior_liczb) + f' = {suma}')

if typ == 'odejmowanie':
    zbior_liczb = []
    ilosc_liczb = int(input('podaj ilość liczb na jakich chcesz wykonać działanie: '))
    for i in range(ilosc_liczb):
        wartosc_liczby = int(input(f'podaj {i + 1} liczbę: '))
        zbior_liczb.append(wartosc_liczby)
        roznica = zbior_liczb[0]
    for liczba in zbior_liczb[1:]:
        roznica -= liczba
    print('-'.join(str(i) for i in zbior_liczb) + f' = {roznica}')

if typ == 'mnozenie':
    zbior_liczb = []
    ilosc_liczb = int(input('podaj ilość liczb na jakich chcesz wykonać działanie: '))
    for i in range(ilosc_liczb):
        wartosc_liczby = int(input(f'podaj {i + 1} liczbę: '))
        zbior_liczb.append(wartosc_liczby)
        wynik = 1
    for liczba in zbior_liczb:
        wynik *= liczba
    print('*'.join(str(i) for i in zbior_liczb) + f' = {wynik}')

if typ == 'dzielenie':
    zbior_liczb = []
    ilosc_liczb = int(input('podaj ilość liczb na jakich chcesz wykonać działanie: '))
    for i in range(ilosc_liczb):
        wartosc_liczby = int(input(f'podaj {i + 1} liczbę: '))
        zbior_liczb.append(wartosc_liczby)
        wynik = zbior_liczb[0]
    for liczba in zbior_liczb[1:]:
        wynik /= liczba
    print(':'.join(str(i) for i in zbior_liczb) + f' = {wynik}')

if typ == 'potegowanie':
    zbior_liczb = []
    pierwsza_liczba = int(input('podaj podstawe: '))
    druga_liczba = int(input('podaj wykladnik: '))
    wynik = pierwsza_liczba ** druga_liczba
    print(pierwsza_liczba, '^', druga_liczba, '=', wynik)

if typ == 'delta':
    aaa = int(input('Podaj wartosc a: '))
    bbb = int(input('Podaj wartosc b: '))
    ccc = int(input('Podaj wartosc c: '))
    b_kwadrat = bbb * bbb
    druga_czesc = 4 * aaa * ccc 
    wynik = b_kwadrat - druga_czesc
    if wynik >= 0:
        deltaaa = math.sqrt(wynik)
        print(f'{b_kwadrat} = {druga_czesc} = {wynik}')
        print(f'√{wynik} = {deltaaa}')
    else: 
        print('bral pierwsiatkow')
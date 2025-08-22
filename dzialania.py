jakie_dzialanie_byku = input(' jakie działanie wykonujemy mordo? ')

def dodawanie():
    zbior = []
    ilosc_liczb = int(input('podaj ilosc liczb ktore bedziemy do siebie dodawali: '))
    for i in range(ilosc_liczb):
        liczba = int(input(f'podaj {i + 1} liczbę: '))
        zbior.append(liczba)
    suma = sum(zbior)
    print('+'.join(str(i) for i in zbior) + f' = {suma}')



def odejmowanie():
    zbior = []
    ilosc_liczb = int(input('podaj ilosc liczb ktore bedziemy od siebie odejmowali: '))
    for i in range(ilosc_liczb):
        liczba = int(input(f'podaj {i + 1} liczbę: '))
        zbior.append(liczba)
    roznica = zbior[0]
    for i in zbior[1:]:
        roznica = roznica - liczba
    print('-'.join(str(i) for i in zbior) + f' = {roznica}')


def mnozenie():
    zbior = []
    ilosc_liczb = int(input('podaj ilsoc liczb jakie bedziemy mnozyli przez siebie: '))
    for i in range(ilosc_liczb):
        liczba = int(input(f'podaj {i + 1} liczbę: '))
        zbior.append(liczba)
    iloczyn = zbior[1]
    for i in zbior[1:]:
        iloczyn = iloczyn * liczba
    print('*'.join(str(i) for i in zbior) + f' = {iloczyn}')

def dzielenie():
    zbior = []
    ilosc_liczb = int(input('podaj ilosc liczb jakie bedziemy dzielili przez siebie: '))
    for i in range(ilosc_liczb):
        liczba = int(input(f'podaj {i + 1} liczbę: '))
        zbior.append(liczba)
    iloraz = zbior[0]
    for i in zbior[1:]:
        iloraz = iloraz // liczba
    print(':'.join(str(i) for i in zbior) + f' = {iloraz}')

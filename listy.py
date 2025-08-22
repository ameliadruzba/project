# stworz liste osob ktoa bedzie pytala o wiek poszczegolnych osob jezeli osoba ma mniej niz 18 to usun ja

imiona = ['Kacper' , 'Wiola' , 'Helga']

#wiek kacpra
wiek_Kacpra = int(input('ile lat ma Kacper? '))
if wiek_Kacpra >= 18:
    print('Wiek umozliwia wpisanie na liste gosci')
else:
    print('proszę wypierdalać Kacper ') 
    imiona.remove('Kacper')
    

#wiek wioli
wiek_wioli = int(input('ile lat ma Wioal? '))
if wiek_wioli >= 18:
    print('Wiek umozliwia wpisanie na liste gosci')
else:
    print('Wiolka nie wychodzi') 
    imiona.remove('Wiola')

#wiek helgi
wiek_helgi = int(input('Ile lat ma Helga '))
if wiek_helgi >=18:
    print('Wiek umoliwa udział w wydarzeiu')
else:
    print('nie dla psa, robisz out Helga')
    imiona.remove('Helga')

print(imiona)
print(' ')

#wpisywanie nowej osoby do listy 1
nowa_osoba = input('wpisz imię osoby, ktora jest chetna na udział w wydarzeniu ')

#sprawdzanie wieku nowej osoby
wiek_nowa_osoba = int(input(f'{nowa_osoba}, ile masz lat?'))
if wiek_nowa_osoba >= 18:
    print('super zostales/as dodany/a do listy gosci widzimy sie niebawem')
    imiona.append(nowa_osoba)
else:
    print('bylo mowione wstep tylko 18+ naura chuje')

print(imiona)
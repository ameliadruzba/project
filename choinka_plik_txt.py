with open('choinka.txt', 'w') as plik:
    count = 0
    space = 15
    while count <= 14:
        count += 1
        space -= 1
        linia = space * ' ' + (2 * count - 1) * '*' + '\n'
        plik.write(linia)
        if count == 15 and space == 0:
            space = 13
            kloda = space * ' ' + 3 * "*" + '\n'
            plik.write(4 * kloda)
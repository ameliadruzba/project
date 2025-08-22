import random

zakres = range(33, 127)
haslo = ''

for i in range(8):
    haslo += chr(random.choice(zakres))

print(haslo)
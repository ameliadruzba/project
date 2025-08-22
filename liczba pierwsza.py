#sprawdzanie czy podana liczba jest liczba pierwszsa

number = int(input('please write number to chceck if it is a prime number: '))

if number <= 1:
    print('your number is not prime')
else:
    prime = True
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            prime = False
            break

if prime:
    print('your number is a prime')
else:
    print('your number is nor a prime')
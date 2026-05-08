def isPrime(number):
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    
    return True


for i in range(2, int(600851475143 ** 0.5) + 1):
    if 600851475143 % i == 0 and isPrime(i):
        print(i)
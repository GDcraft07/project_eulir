def isPrime(number):
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    
    return True

sums = 0

for i in range(2, 2_000_000):
    if isPrime(i):
        sums += i


print(sums)
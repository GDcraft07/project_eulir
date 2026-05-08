def isPali(number):
    if number == int(str(number)[::-1]):
        return True
    return False


maxi = 0

for i in range(800, 1000):
    for j in range(800, 1000):
        if isPali(i * j):
            maxi = max(maxi, i * j)


print(maxi)
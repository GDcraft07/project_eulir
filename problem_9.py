for i in range(1000):
    for j in range(1000):
        if int((i ** 2 + j ** 2) ** 0.5) * int((i ** 2 + j ** 2) ** 0.5) == i ** 2 + j ** 2:
            if i + j + (i ** 2 + j ** 2) ** 0.5 == 1000:
                print(i * j * (i ** 2 + j ** 2) ** 0.5)
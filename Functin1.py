def even(a, b):
    for n in range(a, b):
        if n % 2 == 0:
            print(n, end=' ')

a = 1
b = 20

even(a, b)
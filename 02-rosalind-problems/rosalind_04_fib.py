
def rabbit_population(n, k):
    a = 1
    b = 1

    for month in range(3, n + 1):
        c = b + (k * a)
        a = b
        b = c

    return b


n = int(input("Number of months: "))
k = int(input("Number of offspring pairs: "))

result = rabbit_population(n, k)

print("Rabbit pairs:", result)

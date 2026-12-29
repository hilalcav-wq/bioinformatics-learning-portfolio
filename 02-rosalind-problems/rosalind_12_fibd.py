def mortal_rabbits(n, m):
    age_groups = [1] + [0] * (m - 1)

    for month in range(2, n + 1):
        newborn = sum(age_groups[1:])
        age_groups = [newborn] + age_groups[:-1]

    return sum(age_groups)


n = 18
m = 88

result = mortal_rabbits(n, m)
print(result)

# Rosalind LIA - Independent Alleles

from math import comb


def independent_alleles(k, N):
    total = 2 ** k
    p = 0.25

    probability = 0

    for i in range(N, total + 1):
        probability += (
            comb(total, i) *
            (p ** i) *
            ((1 - p) ** (total - i))
        )

    return probability


if __name__ == "__main__":
    k = 2
    N = 1

    result = independent_alleles(k, N)

    print("Probability:", result)

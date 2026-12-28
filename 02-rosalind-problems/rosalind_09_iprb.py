# Rosalind IPRB - Mendel's First Law

def dominant_probability(k, m, n):
    total = k + m + n

    prob = (
        (k / total) * ((k - 1) / (total - 1)) +
        2 * (k / total) * (m / (total - 1)) +
        2 * (k / total) * (n / (total - 1)) +
        (m / total) * ((m - 1) / (total - 1)) * 0.75 +
        2 * (m / total) * (n / (total - 1)) * 0.5
    )

    return prob


k = 24
m = 15
n = 16

result = dominant_probability(k, m, n)

print("Dominant phenotype probability:", result)

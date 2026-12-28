
# Rosalind Problem 6: HAMM
# Counting Point Mutations
# https://rosalind.info/problems/hamm/

def hamming_distance(dna1, dna2):

    dna1 = "".join(dna1.split()).upper()
    dna2 = "".join(dna2.split()).upper()

    if len(dna1) != len(dna2):
        raise ValueError("DNA sequences must have the same length.")

    valid_bases = set("ATGC")

    if not set(dna1).issubset(valid_bases):
        raise ValueError("DNA 1 contains invalid characters.")

    if not set(dna2).issubset(valid_bases):
        raise ValueError("DNA 2 contains invalid characters.")

    distance = 0

    for i in range(len(dna1)):
        if dna1[i] != dna2[i]:
            distance += 1

    return distance


# Example sequences
dna1 = "GAGCCT"
dna2 = "CATCGT"

result = hamming_distance(dna1, dna2)

print("DNA 1:", dna1)
print("DNA 2:", dna2)
print("Hamming Distance:", result)

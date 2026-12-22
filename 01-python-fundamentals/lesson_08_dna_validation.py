# Lesson 08 – DNA Sequence Validation
# Bioinformatics Learning Portfolio

def validate_dna(dna):
    valid_bases = "ATGC"

    if len(dna) == 0:
        return False

    for nucleotide in dna:
        if nucleotide not in valid_bases:
            return False

    return True


def calculate_gc(dna):
    g = dna.count("G")
    c = dna.count("C")

    return round(((g + c) / len(dna)) * 100, 2)


test_sequences = [
    "ATGCGCTA",
    "ATGXGCTA",
    "",
    "GGGGCCCC"
]

print("DNA VALIDATION AND GC ANALYSIS")
print("------------------------------")

for dna in test_sequences:
    print("DNA:", dna)

    if validate_dna(dna):
        print("Status: Valid")
        print("GC Content:", calculate_gc(dna), "%")
    else:
        print("Status: Invalid or Empty Sequence")

    print("------------------------------")

# Lesson 09 – DNA Reverse Complement
# Bioinformatics Learning Portfolio

def reverse_complement(dna):
    complement = ""

    for nucleotide in dna:
        if nucleotide == "A":
            complement += "T"
        elif nucleotide == "T":
            complement += "A"
        elif nucleotide == "G":
            complement += "C"
        elif nucleotide == "C":
            complement += "G"

    return complement[::-1]


dna_sequences = [
    "ATGCGCTA",
    "ATGCCGTA",
    "GGGGCCCC",
    "ATGCGCGCATAT"
]

print("REVERSE COMPLEMENT ANALYSIS")
print("---------------------------")

for dna in dna_sequences:
    result = reverse_complement(dna)

    print("Original DNA:", dna)
    print("Reverse Complement:", result)
    print("---------------------------")

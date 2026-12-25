
def reverse_complement(dna):
    complement = ""

    for base in dna:
        if base == "A":
            complement += "T"
        elif base == "T":
            complement += "A"
        elif base == "G":
            complement += "C"
        elif base == "C":
            complement += "G"

    reverse_complement = complement[::-1]

    return reverse_complement


dna = input("Enter DNA sequence: ").upper()

result = reverse_complement(dna)

print("Reverse Complement:", result)

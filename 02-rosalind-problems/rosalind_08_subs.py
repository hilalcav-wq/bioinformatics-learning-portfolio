%%writefile rosalind_08_subs.py

# Rosalind SUBS - Finding a Motif in DNA

def find_motif_positions(dna, motif):
    dna = "".join(dna.split()).upper()
    motif = "".join(motif.split()).upper()

    if not dna or not motif:
        raise ValueError("DNA and motif cannot be empty.")

    valid_bases = set("ATGC")

    if not set(dna).issubset(valid_bases):
        raise ValueError("DNA contains invalid characters.")

    if not set(motif).issubset(valid_bases):
        raise ValueError("Motif contains invalid characters.")

    positions = []

    for i in range(len(dna)):
        if dna[i:i + len(motif)] == motif:
            positions.append(i + 1)

    return positions


if __name__ == "__main__":
    dna = "GATATATGCATATACTT"
    motif = "ATAT"

    result = find_motif_positions(dna, motif)

    print("DNA:", dna)
    print("Motif:", motif)
    print("Positions:", *result)


# Lesson 10 – DNA to RNA Transcription and RNA Analysis

def transcribe_dna(dna):
    return dna.replace("T", "U")


def validate_rna(rna):
    valid_bases = "AUGC"

    if len(rna) == 0:
        return False

    for nucleotide in rna:
        if nucleotide not in valid_bases:
            return False

    return True


def calculate_rna_gc(rna):
    g = rna.count("G")
    c = rna.count("C")
    total = len(rna)

    return round(((g + c) / total) * 100, 2)


dna_sequences = [
    "ATGCGCTA",
    "ATGCCGTA",
    "GGGGCCCC",
    "ATGCGCGCATAT"
]

for dna in dna_sequences:
    rna = transcribe_dna(dna)

    print("DNA:", dna)
    print("RNA:", rna)

    if validate_rna(rna):
        print("Status: Valid RNA")
        print("GC Content:", calculate_rna_gc(rna), "%")
    else:
        print("Status: Invalid RNA")

    print("----------------------")

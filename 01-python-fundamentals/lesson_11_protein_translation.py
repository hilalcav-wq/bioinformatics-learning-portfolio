
# LESSON 11 – RNA TO PROTEIN TRANSLATION

# 1. Genetic Code Dictionary
genetic_code = {
    "UUU": "F", "UUC": "F",
    "UUA": "L", "UUG": "L",
    "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S",
    "UAU": "Y", "UAC": "Y",
    "UGU": "C", "UGC": "C",
    "UGG": "W",
    "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
    "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "CAU": "H", "CAC": "H",
    "CAA": "Q", "CAG": "Q",
    "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "AUU": "I", "AUC": "I", "AUA": "I",
    "AUG": "M",
    "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "AAU": "N", "AAC": "N",
    "AAA": "K", "AAG": "K",
    "AGU": "S", "AGC": "S",
    "AGA": "R", "AGG": "R",
    "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
    "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "GAU": "D", "GAC": "D",
    "GAA": "E", "GAG": "E",
    "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G",
    "UAA": "STOP", "UAG": "STOP", "UGA": "STOP"
}


# 2. RNA Validation
def validate_rna(rna):
    valid_bases = "AUGC"

    if len(rna) == 0:
        return False

    for nucleotide in rna:
        if nucleotide not in valid_bases:
            return False

    return True


# 3. RNA to Protein Translation
def translate_rna(rna):

    if not validate_rna(rna):
        print("Invalid RNA sequence!")
        return ""

    protein = ""

    for i in range(0, len(rna), 3):
        codon = rna[i:i+3]

        if len(codon) < 3:
            print("Incomplete codon:", codon)
            break

        amino_acid = genetic_code.get(codon)

        if amino_acid == "STOP":
            print("Stop codon found:", codon)
            break

        if amino_acid is None:
            print("Unknown codon:", codon)
            break

        protein += amino_acid

    return protein


# 4. Test Sequences
test_sequences = [
    "AUGCCAUUUUAA",
    "AUGXYZ",
    "AUGCCAU",
    "AUGGCUUUU"
]


# 5. Run Analysis
for rna in test_sequences:

    print("\nRNA:", rna)

    protein = translate_rna(rna)

    print("Protein:", protein)
    print("------------------------")

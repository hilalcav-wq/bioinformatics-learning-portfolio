%%writefile rosalind_07_prot.py

# Rosalind PROT - Translating RNA into Protein

codon_table = {
    "UUU": "F", "UUC": "F", "UUA": "L", "UUG": "L",
    "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S",
    "UAU": "Y", "UAC": "Y", "UAA": "Stop", "UAG": "Stop",
    "UGU": "C", "UGC": "C", "UGA": "Stop", "UGG": "W",
    "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
    "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "CAU": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "AUU": "I", "AUC": "I", "AUA": "I", "AUG": "M",
    "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "AAU": "N", "AAC": "N", "AAA": "K", "AAG": "K",
    "AGU": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
    "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "GAU": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G"
}


def translate_rna(rna, codon_table):
    rna = "".join(rna.split()).upper()

    if not set(rna).issubset(set("AUGC")):
        raise ValueError("RNA contains invalid characters.")

    protein = ""

    for i in range(0, len(rna), 3):
        codon = rna[i:i+3]

        if len(codon) < 3:
            break

        amino_acid = codon_table[codon]

        if amino_acid == "Stop":
            break

        protein += amino_acid

    return protein


if __name__ == "__main__":
    rna = "AUGUUUCCU"
    protein = translate_rna(rna, codon_table)

    print("RNA:", rna)
    print("Protein:", protein)
    print("Protein length:", len(protein))

# Rosalind Problem 2: Transcribing DNA into RNA
# Problem ID: RNA

def transcribe_dna(dna):
    rna = dna.replace("T", "U")
    return rna

dna = "YOUR_DNA_SEQUENCE_HERE"

rna = transcribe_dna(dna)

print(rna)

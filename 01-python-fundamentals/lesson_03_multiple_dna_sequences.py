
# Lesson 03 – Multiple DNA Sequence Analysis
# Bioinformatics Learning Portfolio

# Store multiple DNA sequences in a list
dna_sequences = [
    "ATGCGCTA",
    "GGGGAAAATTTT",
    "ATGAAACCCGGA",
    "TTTAAAGGGCCC"
]

# Display all DNA sequences
print("DNA SEQUENCE ANALYSIS")
print("---------------------")

# Analyze each DNA sequence
for dna in dna_sequences:

    # Calculate sequence length
    length = len(dna)

    # Count nucleotides
    a = dna.count("A")
    t = dna.count("T")
    g = dna.count("G")
    c = dna.count("C")

    # Calculate GC Content
    gc_content = ((g + c) / length) * 100

    # Display results
    print("DNA Sequence:", dna)
    print("Length:", length)
    print("A:", a)
    print("T:", t)
    print("G:", g)
    print("C:", c)
    print("GC Content:", round(gc_content, 2), "%")
    print("---------------------")


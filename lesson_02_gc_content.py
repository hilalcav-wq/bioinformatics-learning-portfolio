
# Lesson 02: GC Content Analysis

# DNA sequence
dna = "ATGAAACCCGGA"

# Count nucleotides
g = dna.count("G")
c = dna.count("C")

# Calculate total sequence length
total = len(dna)

# Calculate GC content
gc_content = ((g + c) / total) * 100

# Display results
print("DNA sequence:", dna)
print("G count:", g)
print("C count:", c)
print("Total nucleotides:", total)
print("GC Content:", gc_content, "%")

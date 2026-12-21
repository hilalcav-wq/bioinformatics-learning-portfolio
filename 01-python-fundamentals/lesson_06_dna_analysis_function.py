
# Lesson 06 – DNA Analysis Function
# Bioinformatics Learning Portfolio

def analyze_dna(dna):
    # Count nucleotides
    a = dna.count("A")
    t = dna.count("T")
    g = dna.count("G")
    c = dna.count("C")

    # Calculate sequence length
    total = len(dna)

    # Calculate GC and AT content
    gc_content = round(((g + c) / total) * 100, 2)
    at_content = round(((a + t) / total) * 100, 2)

    # Return all analysis results
    return a, t, g, c, total, gc_content, at_content


# Example DNA sequence
dna = "ATGCGCGCATAT"

# Run DNA analysis
result = analyze_dna(dna)

# Unpack returned values
a, t, g, c, total, gc_content, at_content = result

# Display DNA analysis report
print("DNA ANALYSIS REPORT")
print("-------------------")
print("Sequence:", dna)
print("Length:", total)
print("A:", a)
print("T:", t)
print("G:", g)
print("C:", c)
print("GC Content:", gc_content, "%")
print("AT Content:", at_content, "%")

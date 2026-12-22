# Lesson 07 – DNA File Analysis
# Bioinformatics Learning Portfolio

# Step 1: Create a DNA sequence file
dna = "ATGCGCGCATAT"

with open("dna_sequence.txt", "w") as file:
    file.write(dna)

# Step 2: Read the DNA sequence
with open("dna_sequence.txt", "r") as file:
    dna = file.read()

# Step 3: Calculate GC Content
g = dna.count("G")
c = dna.count("C")
total = len(dna)

gc_content = ((g + c) / total) * 100

# Step 4: Generate analysis report
report = (
    "DNA Analysis Report\n"
    "-------------------\n"
    f"Sequence: {dna}\n"
    f"Length: {total}\n"
    f"G: {g}\n"
    f"C: {c}\n"
    f"GC Content: {round(gc_content, 2)} %\n"
)

# Step 5: Save report to a file
with open("dna_analysis_report.txt", "w") as file:
    file.write(report)

print("DNA analysis completed successfully!")
print(report)

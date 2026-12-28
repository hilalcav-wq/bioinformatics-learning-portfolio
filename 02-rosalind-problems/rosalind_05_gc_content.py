# Rosalind Problem 5: Computing GC Content

filename = "rosalind_gc.txt"

records = {}
current_id = None

# Read FASTA file
with open(filename, "r") as file:
    for line in file:
        line = line.strip()

        if line.startswith(">"):
            current_id = line[1:]
            records[current_id] = ""
        else:
            records[current_id] += line

# Calculate GC content
gc_results = {}

for sequence_id, dna in records.items():
    g = dna.count("G")
    c = dna.count("C")

    gc_content = (g + c) / len(dna) * 100
    gc_results[sequence_id] = gc_content

# Find the sequence with highest GC content
highest_id = max(gc_results, key=gc_results.get)
highest_gc = gc_results[highest_id]

print(highest_id)
print(f"{highest_gc:.6f}")


import math

# 1. DNA sequence
DNA = "GTGTTCTCTATTAGGTAGCGGCCCGGCAAAGTGTCCGTCAAGTCTAGGAAAGAGTCGCTGAGGTTATGGCTGGTTTTGCGATTGC"

# 2. GC-content values
GC_contents = [
    0.075, 0.125, 0.205, 0.287, 0.351,
    0.393, 0.445, 0.474, 0.562, 0.600,
    0.705, 0.764, 0.820, 0.844, 0.914
]

# 3. DNA validation
assert len(DNA) > 0
assert set(DNA) <= set("ACGT")

# 4. Calculate log probabilities
results = []

for gc in GC_contents:

    probabilities = {
        "A": (1 - gc) / 2,
        "T": (1 - gc) / 2,
        "G": gc / 2,
        "C": gc / 2
    }

    log_probability = 0

    for nucleotide in DNA:
        log_probability += math.log10(
            probabilities[nucleotide]
        )

    results.append(log_probability)

# 5. Print final results
print("DNA length:", len(DNA))
print("Number of GC-content values:", len(GC_contents))
print("Number of results:", len(results))

print("\nFINAL OUTPUT:")
print(" ".join(f"{value:.3f}" for value in results))

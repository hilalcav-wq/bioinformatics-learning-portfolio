
# Lesson 04 – Biological Sample Metadata Analysis

# Store biological sample information
samples = [
    {
        "sample_id": "S001",
        "organism": "Mus musculus",
        "sequence": "ATGCCCGGTA"
    },
    {
        "sample_id": "S002",
        "organism": "Homo sapiens",
        "sequence": "ATGCGCGCATAT"
    },
    {
        "sample_id": "S003",
        "organism": "Danio rerio",
        "sequence": "GGGGAAAATTTT"
    }
]

# Analyze each DNA sample
for sample in samples:

    dna = sample["sequence"]

    g = dna.count("G")
    c = dna.count("C")
    total = len(dna)

    gc_content = (g + c) / total * 100

    print(
        sample["sample_id"],
        sample["organism"],
        round(gc_content, 2)
    )

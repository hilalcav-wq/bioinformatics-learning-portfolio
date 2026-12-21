
# Lesson 05 – GC Content Classification

samples = [
    {"sample_id": "S001", "sequence": "ATGCCCGGTA"},
    {"sample_id": "S002", "sequence": "GGGGCCCCGG"},
    {"sample_id": "S003", "sequence": "ATATATATAT"}
]

for sample in samples:

    dna = sample["sequence"]

    gc_content = (
        (dna.count("G") + dna.count("C")) / len(dna)
    ) * 100

    if gc_content > 70:
        category = "Very High GC Content"

    elif gc_content > 60:
        category = "High GC Content"

    elif gc_content >= 40:
        category = "Medium GC Content"

    else:
        category = "Low GC Content"

    print(
        sample["sample_id"],
        round(gc_content, 2),
        category
    )

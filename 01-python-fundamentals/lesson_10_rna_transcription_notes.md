
# Lesson 10 – RNA Sequence Analysis and Transcription

## 1. DNA to RNA Transcription

Transcription is the process of producing RNA from a DNA template.

For a coding DNA strand, RNA sequence can be obtained by replacing T with U.

```python
dna = "ATGCGCTA"
rna = dna.replace("T", "U")
```

Output:
- DNA: ATGCGCTA
- RNA: AUGCGCUA

## 2. Transcription Function

```python
def transcribe_dna(dna):
    return dna.replace("T", "U")
```

## 3. RNA Validation

Valid RNA nucleotides:
- A – Adenine
- U – Uracil
- G – Guanine
- C – Cytosine

```python
def validate_rna(rna):
    valid_bases = "AUGC"

    if len(rna) == 0:
        return False

    for nucleotide in rna:
        if nucleotide not in valid_bases:
            return False

    return True
```

## 4. RNA GC Content

Formula:

GC Content = (G + C) / Total Length × 100

```python
def calculate_rna_gc(rna):
    g = rna.count("G")
    c = rna.count("C")
    total = len(rna)

    return round(((g + c) / total) * 100, 2)
```

## Skills Practiced

- DNA to RNA transcription
- Python functions
- Multiple sequence processing
- RNA sequence validation
- GC content calculation

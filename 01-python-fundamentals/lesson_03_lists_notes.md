
# Lesson 3: Python Lists, For Loops and Multiple DNA Sequences

## 1. Learning Objectives

In this lesson, I learned how to:
- Store multiple DNA sequences using Python lists.
- Access list elements using indexing.
- Add new sequences using append().
- Use for loops to process multiple DNA sequences.
- Count nucleotides automatically.
- Calculate GC Content for multiple DNA sequences.

## 2. Python Lists

A list stores multiple elements in one variable.

```python
dna_sequences = [
    "ATGCGCTA",
    "GGGGAAAATTTT",
    "ATGAAACCCGGA"
]
```

## 3. List Indexing

Python indexing starts at 0.

```python
print(dna_sequences[0])
print(dna_sequences[1])
print(dna_sequences[2])
```

## 4. List Length and Append

`len()` returns the number of elements in a list.

`append()` adds a new element to the list.

```python
print(len(dna_sequences))

dna_sequences.append("ATATGGCC")

print(len(dna_sequences))
```

## 5. For Loops

A for loop processes each element in a list automatically.

```python
for dna in dna_sequences:
    print(dna)
```

## 6. DNA Sequence Length Analysis

```python
for dna in dna_sequences:
    print("DNA:", dna)
    print("Length:", len(dna))
```

## 7. Nucleotide Counting

The count() method counts individual nucleotides.

```python
for dna in dna_sequences:
    a = dna.count("A")
    t = dna.count("T")
    g = dna.count("G")
    c = dna.count("C")

    print("A:", a)
    print("T:", t)
    print("G:", g)
    print("C:", c)
```

## 8. GC Content Analysis

GC Content measures the percentage of guanine (G) and cytosine (C) in a DNA sequence.

Formula:

GC Content = ((G + C) / Total Nucleotides) * 100

```python
for dna in dna_sequences:
    g = dna.count("G")
    c = dna.count("C")
    total = len(dna)

    gc_content = ((g + c) / total) * 100

    print("GC Content:", round(gc_content, 2), "%")
```

## 9. Biological Importance of GC Content

GC Content is useful in:
- PCR primer design
- NGS quality control
- Genome analysis
- CpG island studies
- Microbial genomics
- RNA-seq quality assessment

GC Content can provide information about nucleotide composition, but it does not describe the order of nucleotides.

## 10. Important Concepts

- List: Stores multiple sequences.
- Indexing: Accesses individual list elements.
- append(): Adds a new element.
- for loop: Processes multiple elements automatically.
- count(): Counts nucleotides.
- len(): Calculates sequence length.
- GC Content: Measures the percentage of G and C.

## 11. What I Learned

I can now use Python to process multiple DNA sequences automatically instead of analyzing each sequence manually.

This is an important foundation for future bioinformatics and NGS data analysis.

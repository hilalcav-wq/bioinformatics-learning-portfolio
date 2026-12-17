# Lesson 01 – Python Fundamentals for Bioinformatics

## Learning Objectives
- Understand Python variables.
- Learn basic data types.
- Work with DNA sequences as strings.
- Use basic Python functions.

## 1. Variables

```python
dna = "ATGCGCTA"
```

A variable stores information. Here, `dna` stores a DNA sequence.

## 2. Data Types
- String (`str`): Text and DNA sequences.
- Integer (`int`): Whole numbers.
- Float (`float`): Decimal numbers.

## 3. Basic Functions

```python
print(dna)
print(len(dna))
```

- `print()` displays information.
- `len()` returns the length of a sequence.

## 4. Indexing and Slicing

```python
dna = "ATGCGTACGCTA"

print(dna[0])
print(dna[0:3])
```

- Indexing starts at 0.
- Slicing extracts a section of a sequence.

## 5. String Manipulation

```python
dna = "atgcatggccaa"

print(dna.upper())
print(dna.lower())
print(dna.count("a"))
```

- `upper()` converts letters to uppercase.
- `lower()` converts letters to lowercase.
- `count()` counts a specific character.

## 6. Nucleotide Composition

```python
dna = "ATGAAACCCGGA"

a = dna.count("A")
t = dna.count("T")
g = dna.count("G")
c = dna.count("C")

print("A:", a)
print("T:", t)
print("G:", g)
print("C:", c)
print("Total:", len(dna))
```

Expected results:
- A = 5
- T = 1
- G = 3
- C = 3
- Total = 12

## Key Takeaways

Python can be used to process DNA sequences and calculate nucleotide composition.

## Next Lesson

GC Content Calculation

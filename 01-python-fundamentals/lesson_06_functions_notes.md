
# Lesson 06 – Python Functions in Bioinformatics

## 1. What are Functions?

Functions are reusable blocks of code designed to perform specific tasks.

In bioinformatics, functions help automate repetitive tasks such as DNA sequence analysis, nucleotide counting and GC content calculation.

## 2. Defining a Function

Python uses the `def` keyword to define a function.

```python
def calculate_gc(dna):
    g = dna.count("G")
    c = dna.count("C")
    return (g + c) / len(dna) * 100
```

- `def`: Defines a function.
- `calculate_gc`: Function name.
- `dna`: Parameter.
- `return`: Sends the calculated result back.

## 3. Function Parameters

Parameters allow us to provide different DNA sequences to the same function.

```python
dna1 = "ATGCGCTA"
dna2 = "GGGGAAAATTTT"

print(calculate_gc(dna1))
print(calculate_gc(dna2))
```

## 4. Functions and For Loops

Functions can be combined with loops to analyze multiple DNA sequences.

```python
dna_sequences = [
    "ATGCGCTA",
    "GGGGAAAATTTT",
    "ATGAAACCCGGA"
]

for dna in dna_sequences:
    gc = calculate_gc(dna)
    print(dna, "GC Content:", round(gc, 2), "%")
```

## 5. Return vs Print

- `return` sends a value back from a function.
- `print()` only displays information on the screen.
- Functions without an explicit return statement return `None`.

## 6. Multiple Return Values

Python functions can return multiple values using tuples.

```python
def analyze_dna(dna):
    a = dna.count("A")
    t = dna.count("T")
    g = dna.count("G")
    c = dna.count("C")
    total = len(dna)
    gc_content = ((g + c) / total) * 100

    return a, t, g, c, total, gc_content
```

## 7. Tuple Unpacking

Returned values can be assigned to separate variables.

```python
result = analyze_dna("ATGCGCGCATAT")

a, t, g, c, total, gc_content = result
```

## Skills Practiced

- Defining Python functions
- Using parameters and return statements
- Reusing code for different DNA sequences
- Combining functions with for loops
- Returning multiple values
- Tuple unpacking
- Basic DNA sequence analysis

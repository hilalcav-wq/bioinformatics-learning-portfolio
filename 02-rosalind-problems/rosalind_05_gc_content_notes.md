# Rosalind Problem 5: Computing GC Content

## Problem Description
Given a collection of DNA sequences in FASTA format, identify the sequence with the highest GC content.

## Biological Background
GC content is the percentage of guanine (G) and cytosine (C) nucleotides in a DNA sequence.

**Formula:**

GC Content (%) = ((G + C) / Total Length) × 100

## Python Concepts Used
- File handling
- Reading FASTA files
- Dictionaries
- For loops
- String methods (`count()`)
- `len()` function
- `max()` function
- Floating-point formatting

## Example
DNA sequence: `ATATGGCC`

G = 2  
C = 2  
Total length = 8

GC Content = (4 / 8) × 100 = 50%

## Dataset Result
Highest GC content:

- **Sequence ID:** Rosalind_4504
- **GC Content:** 54.534161%

## Key Learning Outcomes
- Learned how to read multiple DNA sequences from a FASTA file.
- Calculated GC content for multiple DNA sequences.
- Stored results using dictionaries.
- Identified the sequence with the highest GC content using `max()`.

## Rosalind Status
Accepted

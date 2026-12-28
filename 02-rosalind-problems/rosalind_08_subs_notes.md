%%writefile rosalind_08_subs_notes.md

# Rosalind SUBS - Finding a Motif in DNA

## Problem
Find all positions where a short DNA sequence (motif) appears within a longer DNA sequence.

## Biological Concepts
- DNA motif
- Motif searching
- Overlapping matches

## Method
1. Read the DNA sequence and motif.
2. Compare DNA substrings with the motif.
3. Record all matching positions.
4. Convert zero-based indexing to one-based indexing.
5. Return all matching positions.

## Python Concepts
- String slicing
- For loops
- Lists
- append()
- Functions
- Conditional statements
- Input validation
- Set operations

## Example

DNA: GATATATGCATATACTT

Motif: ATAT

Positions: 2 4 10

## Key Learning
Finding DNA motifs using Python, including overlapping matches.

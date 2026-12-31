
# PROB – Introduction to Random Strings

## Problem
Calculate the log10 probability of a DNA sequence
for different GC-content values.

## Concepts Learned
- GC-content
- Nucleotide probabilities
- Probability calculation
- Logarithms (log10)
- Python dictionaries
- For loops
- Lists and append()
- String formatting

## Biological Explanation

GC-content represents the combined proportion of
Guanine (G) and Cytosine (C) in a DNA sequence.

The probabilities are calculated as follows:

- P(G) = GC-content / 2
- P(C) = GC-content / 2
- P(A) = (1 - GC-content) / 2
- P(T) = (1 - GC-content) / 2

The probability of a DNA sequence is calculated by
multiplying the probabilities of its nucleotides.

To avoid extremely small numbers, the log10 of the
probability is calculated.

## Python Methods
- math.log10()
- for loop
- Dictionary
- list.append()
- String formatting with :.3f

## Validation
- DNA sequence contains only A, C, G and T.
- 15 GC-content values were processed.
- 15 probability results were generated.
- Output matched the Rosalind sample format.

## Result
Solved successfully – Rosalind accepted.

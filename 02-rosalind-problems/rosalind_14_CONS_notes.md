
# CONS – Consensus and Profile

## Problem
Given a collection of DNA sequences in FASTA format,
construct a consensus sequence and a profile matrix.

## Concepts Learned
- FASTA file parsing
- Dictionary
- Nested loops
- Nucleotide counting
- Profile Matrix
- Consensus Sequence
- Data validation

## Biological Explanation
A profile matrix shows how many times each nucleotide
(A, C, G, T) appears at every position in the DNA sequences.

The consensus sequence is formed by selecting the most
frequent nucleotide at each position.

## Validation
- All sequences must have equal length.
- Only valid DNA nucleotides (A, C, G, T) are accepted.
- Each profile position must sum to the total number of sequences.

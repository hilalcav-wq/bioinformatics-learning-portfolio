
# Rosalind 13 – GRPH: Overlap Graphs

## Problem Description
Given a collection of DNA sequences in FASTA format, construct the overlap graph.

A directed edge exists from sequence A to sequence B if:
- The last 3 nucleotides of sequence A
- Match the first 3 nucleotides of sequence B.

A sequence cannot form an edge with itself.

## Concepts Learned

- FASTA file parsing
- Python dictionaries
- String slicing
- Prefix and suffix
- Nested loops
- Conditional statements
- Directed graphs
- Sequence overlap detection

## Python Methods Used

- `open()`
- `read()`
- `strip()`
- `startswith()`
- `items()`
- `append()`

## Key Code Explanation

- `dna1[-3:]`: Extracts the last three nucleotides.
- `dna2[:3]`: Extracts the first three nucleotides.
- `id1 != id2`: Prevents self-connections.
- `edges.append((id1, id2))`: Stores a directed connection.

## Result

- Dataset: 100 DNA sequences
- Overlap length (k): 3
- Directed edges: 154
- Rosalind status: Solved

## Biological Relevance

Overlap graphs are used in genome assembly to identify relationships between DNA fragments.

They help reconstruct longer DNA sequences from shorter overlapping reads.

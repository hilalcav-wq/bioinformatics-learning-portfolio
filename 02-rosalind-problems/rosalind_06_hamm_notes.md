
# Rosalind Problem 6: HAMM
## Counting Point Mutations

**Problem:** https://rosalind.info/problems/hamm/

### Objective
Calculate the Hamming Distance between two DNA sequences.

Hamming Distance is the number of positions at which two sequences differ.

### Example

DNA 1: GAGCCT  
DNA 2: CATCGT

Hamming Distance: 3

### Python Concepts Used
- Functions
- For loops
- Conditional statements
- String indexing
- String comparison
- Input validation

### Method
1. Read two DNA sequences.
2. Remove whitespace and convert sequences to uppercase.
3. Check whether both sequences have the same length.
4. Compare the nucleotides at each position.
5. Increase the distance counter when two nucleotides differ.
6. Return the final Hamming Distance.

### Key Learning Points
- Comparing DNA sequences position by position.
- Counting nucleotide differences.
- Understanding Hamming Distance.
- Validating biological sequence data.

### Result
Rosalind status: **Solved**

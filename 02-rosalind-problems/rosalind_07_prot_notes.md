%%writefile rosalind_07_prot_notes.md

# Rosalind PROT - Translating RNA into Protein

## Problem
Translate an RNA sequence into a protein sequence using the standard genetic code.

## Biological Concepts

- **RNA:** A nucleic acid sequence containing A, U, G, and C.
- **Codon:** A group of three RNA nucleotides.
- **Amino acid:** The building block of proteins.
- **Translation:** The process of converting RNA information into an amino acid sequence.
- **Stop codon:** A codon that signals the end of translation.

## Method

1. Store the standard genetic code in a Python dictionary.
2. Read the RNA sequence in groups of three nucleotides.
3. Match each codon with its corresponding amino acid.
4. Stop translation when a stop codon is encountered.
5. Join the amino acids to obtain the protein sequence.

## Python Concepts

- Dictionaries
- Functions
- For loops
- String slicing
- Conditional statements
- Input validation

## Example

RNA:
AUGUUUCCU

Protein:
MFP

Protein length:
3

## Key Learning

This problem demonstrates how the genetic code is used to translate an RNA sequence into a protein sequence.

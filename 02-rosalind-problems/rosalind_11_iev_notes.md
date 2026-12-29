# Rosalind IEV – Calculating Expected Offspring

## Problem
Calculate the expected number of offspring showing
the dominant phenotype based on six genotype pairings.

Each couple produces two offspring.

## Genotype Pairings

| Pairing | Probability of dominant phenotype |
|---|---:|
| AA × AA | 1.00 |
| AA × Aa | 1.00 |
| AA × aa | 1.00 |
| Aa × Aa | 0.75 |
| Aa × aa | 0.50 |
| aa × aa | 0.00 |

## Mathematical Concept
Expected Value:

Expected offspring = Number of couples × 2 × Probability

The total expected offspring is the sum of the
expected values from all six genotype pairings.

## Python Concepts
- Functions
- Lists
- List indexing
- For loops
- Probability calculations
- Expected value

## Key Learning
Expected value represents the statistically expected
number of offspring with a dominant phenotype.

The result does not have to be a whole number.

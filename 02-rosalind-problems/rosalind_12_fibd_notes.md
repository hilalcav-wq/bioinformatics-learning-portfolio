# FIBD – Mortal Fibonacci Rabbits

## Problem
Calculate the number of rabbit pairs after `n` months, considering that each rabbit pair lives for only `m` months.

## Concepts Learned

- **Age groups:** Tracking rabbit pairs according to their age.
- **Population modeling:** Simulating births and deaths over time.
- **Lists:** Storing the number of rabbit pairs in each age group.
- **List slicing:** Using `age_groups[1:]` and `age_groups[:-1]`.
- **Loops:** Updating the population month by month.
- **Functions:** Using parameters `n` and `m` to solve different inputs.

## Algorithm

1. Initialize the first rabbit pair in the first age group.
2. Calculate newborn pairs from all groups old enough to reproduce.
3. Shift the age groups forward by one month.
4. Remove pairs that reach the end of their lifespan.
5. Sum all age groups to calculate the total population.

## Python Implementation

```python
def mortal_rabbits(n, m):
    age_groups = [1] + [0] * (m - 1)

    for month in range(2, n + 1):
        newborn = sum(age_groups[1:])
        age_groups = [newborn] + age_groups[:-1]

    return sum(age_groups)
```

## Example

Input:
- `n = 18`
- `m = 88`

Output:
- `2584`

## Key Takeaway

This problem introduced age-group-based population simulation and showed how lists can represent biological populations with limited lifespans.

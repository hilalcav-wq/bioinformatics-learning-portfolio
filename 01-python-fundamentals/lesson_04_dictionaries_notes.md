
# Lesson 04 – Python Dictionaries

## 1. What is a Dictionary?

A Python dictionary stores information as key-value pairs.

Example:

```python
gene = {
    "gene_name": "BRCA1",
    "organism": "Homo sapiens",
    "sequence": "ATGCGCTA"
}
```

## 2. Accessing Values

```python
print(gene["gene_name"])
print(gene["organism"])
print(gene["sequence"])
```

## 3. Adding New Information

```python
gene["gc_content"] = 50.0
gene["analysis_status"] = "Completed"
```

## 4. Updating Values

```python
gene["analysis_status"] = "In Progress"
```

## 5. Dictionary Methods

- `keys()` – Returns all keys.
- `values()` – Returns all values.
- `items()` – Returns key-value pairs.

Example:

```python
for key, value in gene.items():
    print(key, ":", value)
```

## 6. Bioinformatics Application

Dictionaries can store biological sample metadata, including:

- Sample ID
- Organism
- DNA sequence
- Tissue type
- GC content
- Analysis status

## 7. What I Practiced

- Creating dictionaries
- Accessing dictionary values
- Adding and updating information
- Using keys(), values() and items()
- Combining lists and dictionaries
- Calculating GC content for multiple DNA samples

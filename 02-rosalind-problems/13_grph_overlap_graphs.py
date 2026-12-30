
def read_fasta(filename):
    sequences = {}
    current_id = None

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line.startswith(">"):
                current_id = line[1:]
                sequences[current_id] = ""

            elif line:
                sequences[current_id] += line

    return sequences


def find_overlaps(sequences, k=3):
    edges = []

    for id1, dna1 in sequences.items():
        for id2, dna2 in sequences.items():

            if id1 != id2:
                if dna1[-k:] == dna2[:k]:
                    edges.append((id1, id2))

    return edges


# Read FASTA sequences
sequences = read_fasta("rosalind_grph.txt")

# Find overlap connections
edges = find_overlaps(sequences, k=3)

# Print the directed edges
for id1, id2 in edges:
    print(id1, id2)

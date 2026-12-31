
def read_fasta(filename):
    sequences = {}
    current_id = None

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                current_id = line[1:]
                sequences[current_id] = ""
            else:
                sequences[current_id] += line

    return sequences


def solve_cons(sequences):
    sequence_length = len(next(iter(sequences.values())))

    profile = {
        "A": [0] * sequence_length,
        "C": [0] * sequence_length,
        "G": [0] * sequence_length,
        "T": [0] * sequence_length
    }

    for dna in sequences.values():
        for position, nucleotide in enumerate(dna):
            profile[nucleotide][position] += 1

    consensus = ""

    for position in range(sequence_length):
        most_common = max(
            "ACGT",
            key=lambda nucleotide: profile[nucleotide][position]
        )
        consensus += most_common

    return consensus, profile


sequences = read_fasta("rosalind_cons.txt")

assert len(sequences) > 0
assert len({len(dna) for dna in sequences.values()}) == 1
assert all(set(dna) <= set("ACGT") for dna in sequences.values())

consensus, profile = solve_cons(sequences)

print(consensus)

for nucleotide in "ACGT":
    print(nucleotide + ":", *profile[nucleotide])

# Rosalind IEV - Calculating Expected Offspring

def expected_dominant_offspring(couples):

    probabilities = [1, 1, 1, 0.75, 0.5, 0]

    expected_offspring = 0

    for i in range(6):
        expected_offspring += couples[i] * 2 * probabilities[i]

    return expected_offspring


if __name__ == "__main__":

    couples = [16629, 16005, 17107, 17419, 18916, 1876]

    result = expected_dominant_offspring(couples)

    print("Expected dominant offspring:", result)

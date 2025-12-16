def recall_at_k(actual, predicted, k=10):
    actual = set(actual)
    predicted = predicted[:k]
    return len(actual & set(predicted)) / len(actual)

def mean_recall(dataset):
    scores = []
    for row in dataset:
        scores.append(recall_at_k(row["actual"], row["predicted"]))
    return sum(scores) / len(scores)

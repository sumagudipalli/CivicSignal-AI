from sentence_transformers import SentenceTransformer
from sklearn.cluster import DBSCAN
import numpy as np

MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"

_model = None


def load_model():
    global _model

    if _model is None:
        print("Loading multilingual AI model...")
        _model = SentenceTransformer(MODEL_NAME)

    return _model


def cluster_opinions(opinions, categories):

    if len(opinions) != len(categories):
        raise ValueError("Opinions and categories must have equal lengths.")

    model = load_model()

    embeddings = model.encode(
        opinions,
        normalize_embeddings=True
    )

    labels = [-1] * len(opinions)

    # Group opinions only within their selected categories
    category_groups = {}

    for index, category in enumerate(categories):
        category_groups.setdefault(category, []).append(index)

    group_number = 0

    for category, indices in category_groups.items():

        if len(indices) < 2:
            continue

        category_embeddings = np.array(
            [embeddings[index] for index in indices]
        )

        clustering = DBSCAN(
            eps=0.35,
            min_samples=2,
            metric="cosine"
        )

        category_labels = clustering.fit_predict(
            category_embeddings
        )

        for position, label in enumerate(category_labels):

            if label != -1:
                labels[indices[position]] = (
                    group_number + label
                )

        group_number += (
            max(category_labels) + 1
            if max(category_labels) >= 0
            else 0
        )

    return labels

# ---------------------------------
# DUPLICATE OPINION DETECTION
# ---------------------------------

def find_duplicate_opinions(opinions, categories, threshold=0.90):

    if len(opinions) != len(categories):
        raise ValueError("Opinions and categories must have equal lengths.")

    if len(opinions) < 2:
        return []

    model = load_model()

    embeddings = model.encode(
        opinions,
        normalize_embeddings=True
    )

    similarity_matrix = np.dot(
        embeddings,
        embeddings.T
    )

    duplicates = []

    for i in range(len(opinions)):

        for j in range(i + 1, len(opinions)):

            # Compare only opinions from the same category
            if categories[i] != categories[j]:
                continue

            similarity = float(similarity_matrix[i][j])

            if similarity >= threshold:

                duplicates.append({
                    "Opinion 1": opinions[i],
                    "Opinion 2": opinions[j],
                    "Similarity": round(similarity * 100, 2)
                })

    return duplicates
# ---------------------------------
# PUBLIC CONCERN RANKING
# ---------------------------------

def rank_opinion_groups(labels):

    group_counts = {}

    for label in labels:

        if label != -1:
            group_counts[label] = (
                group_counts.get(label, 0) + 1
            )

    ranked_groups = sorted(
        group_counts.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_groups
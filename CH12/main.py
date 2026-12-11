"""
Lab: "You Are Your Neighbors" -- Classification, Regression, and KNN
"""

import math

# ---------------------------------------------------------------------------
# PART 1: Features and distance
# ---------------------------------------------------------------------------

FRUITS = [
    {"size": 5, "redness": 2, "label": "orange"},
    {"size": 6, "redness": 3, "label": "orange"},
    {"size": 5, "redness": 1, "label": "orange"},
    {"size": 6, "redness": 4, "label": "orange"},
    {"size": 7, "redness": 3, "label": "orange"},
    {"size": 6, "redness": 2, "label": "orange"},
    {"size": 9, "redness": 6, "label": "grapefruit"},
    {"size": 10, "redness": 7, "label": "grapefruit"},
    {"size": 9, "redness": 8, "label": "grapefruit"},
    {"size": 11, "redness": 6, "label": "grapefruit"},
    {"size": 10, "redness": 9, "label": "grapefruit"},
    {"size": 9, "redness": 7, "label": "grapefruit"},
]

NEW_FRUIT = {"size": 7, "redness": 5}


def extract_features(item):
    """Turn a fruit dict into the list [size, redness]."""
    size = item["size"]
    redness = item["redness"]
    return [size, redness]


def euclidean_distance(a, b):
    """Straight-line distance between two equal-length feature lists."""
    total = 0
    for i in range(len(a)):
        diff = a[i] - b[i]
        total += diff ** 2
    return math.sqrt(total)


def k_nearest(training_set, new_item, k):
    """Return the k training items closest to new_item, nearest first."""
    # The key lambda computes the Euclidean distance between each training
    # item's features and new_item's features, so sorted() orders the
    # training set from nearest to farthest.
    sorted_by_distance = sorted(
        training_set,
        key=lambda item: euclidean_distance(item["features"], new_item["features"]),
    )
    return sorted_by_distance[:k]


# ---------------------------------------------------------------------------
# Core KNN endings
# ---------------------------------------------------------------------------

def classify(neighbors):
    """Majority vote among neighbor labels."""
    counts = {}
    for neighbor in neighbors:
        label = neighbor["label"]
        counts[label] = counts.get(label, 0) + 1

    best_label = None
    best_count = -1
    for label, count in counts.items():
        if count > best_count:
            best_count = count
            best_label = label
    return best_label


def predict_rating(neighbors):
    """Average of neighbor values."""
    total = 0
    for neighbor in neighbors:
        total += neighbor["value"]
    return total / len(neighbors)


# ---------------------------------------------------------------------------
# PART 2: The two ways KNN goes wrong
# ---------------------------------------------------------------------------

TRAINING_SET_A = [
    {"features": [1, 1], "label": "cat"},
    {"features": [1, 2], "label": "cat"},
    {"features": [2, 1], "label": "cat"},
    {"features": [1, 3], "label": "cat"},
    {"features": [3, 1], "label": "cat"},
    {"features": [2, 3], "label": "cat"},
    {"features": [3, 2], "label": "cat"},
    {"features": [2, 2], "label": "dog"},  # mislabeled outlier, right next to the test point!
    {"features": [8, 8], "label": "dog"},
    {"features": [9, 9], "label": "dog"},
    {"features": [8, 9], "label": "dog"},
    {"features": [9, 8], "label": "dog"},
    {"features": [10, 10], "label": "dog"},
    {"features": [8, 10], "label": "dog"},
    {"features": [10, 8], "label": "dog"},
]

TEST_POINT_A = {"features": [2, 2]}

TRAINING_SET_B_RAW = [
    {"features": [150, 4], "label": "healthy"},
    {"features": [160, 5], "label": "healthy"},
    {"features": [140, 4], "label": "healthy"},
    {"features": [155, 5], "label": "healthy"},
    {"features": [700, 2], "label": "junk"},
    {"features": [750, 1], "label": "junk"},
    {"features": [680, 2], "label": "junk"},
    {"features": [720, 1], "label": "junk"},
]

TEST_POINT_B = {"features": [500, 5]}


def normalize(dataset):
    """Min-max rescale every feature column to 0-1. Returns a new list."""
    num_features = len(dataset[0]["features"])

    mins = []
    maxs = []
    for i in range(num_features):
        column_values = [item["features"][i] for item in dataset]
        mins.append(min(column_values))
        maxs.append(max(column_values))

    normalized = []
    for item in dataset:
        new_features = []
        for i in range(num_features):
            value = item["features"][i]
            if maxs[i] == mins[i]:
                scaled = 0.0  # no variation in this column; avoid dividing by zero
            else:
                scaled = (value - mins[i]) / (maxs[i] - mins[i])
            new_features.append(scaled)
        new_item = dict(item)
        new_item["features"] = new_features
        normalized.append(new_item)
    return normalized


# ---------------------------------------------------------------------------
# PART 3: Regression
# ---------------------------------------------------------------------------

USERS = [
    {"name": "Alice", "ratings": {"Inception": 5, "Titanic": 3, "Avatar": 4, "Up": 5}},
    {"name": "Bob", "ratings": {"Inception": 4, "Titanic": 2, "Avatar": 5, "Up": 4}},
    {"name": "Carol", "ratings": {"Inception": 1, "Titanic": 5, "Avatar": 2, "Up": 2}},
    {"name": "Dave", "ratings": {"Inception": 2, "Titanic": 4, "Avatar": 1, "Up": 3}},
    {"name": "Eve", "ratings": {"Inception": 5, "Titanic": 2, "Avatar": 4, "Up": 5}},
]

TARGET_USER = {"name": "Frank", "ratings": {"Inception": 5, "Titanic": 3, "Avatar": 4}}


def recommend(user, users, k):
    """Predict the target user's rating for the one movie they haven't rated.

    Returns (movie_title, predicted_rating).
    """
    all_movies = set()
    for other in users:
        all_movies.update(other["ratings"].keys())

    unrated_movies = [m for m in all_movies if m not in user["ratings"]]
    if not unrated_movies:
        raise ValueError("Target user has already rated every movie.")
    movie_to_predict = unrated_movies[0]

    shared_movies = list(user["ratings"].keys())
    user_features = [user["ratings"][m] for m in shared_movies]

    candidates = []
    for other in users:
        if movie_to_predict not in other["ratings"]:
            continue
        candidates.append({
            "features": [other["ratings"].get(m, 0) for m in shared_movies],
            "value": other["ratings"][movie_to_predict],
            "name": other["name"],
        })

    neighbors = k_nearest(candidates, {"features": user_features}, k)
    return movie_to_predict, predict_rating(neighbors)


def main():
    print("=" * 70)
    print("PART 1: Features and distance")
    print("=" * 70)

    training_fruits = [
        {"features": extract_features(f), "label": f["label"]} for f in FRUITS
    ]
    new_fruit_features = extract_features(NEW_FRUIT)
    print("New fruit features (size, redness):", new_fruit_features)

    sample = training_fruits[0]
    dist = euclidean_distance(sample["features"], new_fruit_features)
    print(f"Distance to first training fruit {sample['features']}: {dist:.2f}")

    neighbors = k_nearest(training_fruits, {"features": new_fruit_features}, 3)
    print("3 nearest neighbors:")
    for n in neighbors:
        print(f"  features={n['features']} label={n['label']}")
    print(f"Predicted label for new fruit: {classify(neighbors)}")

    print()
    print("=" * 70)
    print("PART 2a: Failure mode -- the wrong k")
    print("=" * 70)
    # k=1: the single closest point is the mislabeled "dog" sitting exactly
    #      on the test point, so one bad label decides the whole answer.
    # k=3: a few neighbors outvote the outlier, so the real cat cluster wins.
    # k=15: every training point votes, so location stops mattering and the
    #       bigger class overall (8 dogs vs 7 cats) wins, even though the
    #       test point is deep inside the cat cluster.
    for k in [1, 3, 15]:
        prediction_a = classify(k_nearest(TRAINING_SET_A, TEST_POINT_A, k))
        print(f"k={k:2d} -> {prediction_a}")

    print()
    print("=" * 70)
    print("PART 2b: Failure mode -- unscaled features")
    print("=" * 70)
    neighbors_raw = k_nearest(TRAINING_SET_B_RAW, TEST_POINT_B, 3)
    print(f"Raw features prediction: {classify(neighbors_raw)}")

    # Normalize the training set and test point together so they share
    # the same min/max for each feature.
    combined = TRAINING_SET_B_RAW + [{"features": TEST_POINT_B["features"]}]
    combined_norm = normalize(combined)
    train_norm = combined_norm[:-1]
    test_norm = combined_norm[-1]
    neighbors_norm = k_nearest(train_norm, test_norm, 3)
    print(f"Normalized features prediction: {classify(neighbors_norm)}")
    # The weight in grams (values in the hundreds) was drowning out the
    # 1-5 quality rating. Distance math doesn't know grams and stars are
    # different units, so the bigger numbers dominated until we rescaled.

    print()
    print("=" * 70)
    print("PART 3: Same neighbors, different question -- regression")
    print("=" * 70)
    demo_training = [
        {
            "features": extract_features(f),
            "label": f["label"],
            "value": f["redness"],
        }
        for f in FRUITS
    ]
    demo_neighbors = k_nearest(demo_training, {"features": new_fruit_features}, 3)

    # Only the "ending" changed: k_nearest ran once and found the neighbors,
    # then classify() takes a vote while predict_rating() takes an average.
    print(f"  classify(neighbors)       -> {classify(demo_neighbors)}")
    print(f"  predict_rating(neighbors) -> {predict_rating(demo_neighbors):.2f}")

    movie, rating = recommend(TARGET_USER, USERS, 3)
    print(f"Predicted rating for {TARGET_USER['name']} on '{movie}': {rating:.2f}")

    # Reflection: for restaurants I'd extract average price, cuisine type
    # (encoded as a number), distance from home, and average star rating.
    # If one feature were identical for every restaurant (say they're all
    # in the same city), it would add the same amount to every distance,
    # so it could never help tell restaurants apart. It becomes irrelevant
    # to the prediction, the opposite problem of unscaled features.


if __name__ == "__main__":
    main()
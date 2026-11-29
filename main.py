
import re
import random
from array import array
from pathlib import Path

# load the tweets from the file
def load_tweets(filename):
    with open(filename, "r", encoding="utf-8") as file:
        tweets = file.readlines()
    return tweets


# clean up each tweet
def preprocess_tweet(tweet):
    # skip the tweet id and timestamp to get just the text
    parts = tweet.strip().split("|", 2)
    if len(parts) != 3:
        return None

    text = parts[2]

    # remove mentions that start with @
    text = re.sub(r"@\S+", "", text)

    # take out the hashtag symbol but keep the word
    text = text.replace("#", "")

    # remove links from the tweet
    text = re.sub(r"https?://\S+|www\.\S+", "", text)

    # make all the text lowercase
    text = text.lower()

    return text.strip()


# Jaccard distance between two sets of words
def jaccard_distance(a, b):
    union = a | b
    if not union:
        return 0.0
    return 1 - len(a & b) / len(union)


# Cache squared distances so the five runs can reuse them.
def build_distances(tweets):
    n = len(tweets)
    distances = [array('d', [0.0]) * n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            d = jaccard_distance(tweets[i], tweets[j]) ** 2
            distances[i][j] = d
            distances[j][i] = d
    return distances


def assign_clusters(distances, centroids):
    clusters = [[] for _ in centroids]
    owners = {tweet: c for c, tweet in enumerate(centroids)}
    for i, row in enumerate(distances):
        if i in owners:
            c = owners[i]
        else:
            c = min(range(len(centroids)), key=lambda c: row[centroids[c]])
        clusters[c].append(i)
    return clusters


def kmeans(distances, k, seed=42, max_iterations=100):
    centroids = random.Random(seed).sample(range(len(distances)), k)
    for iteration in range(1, max_iterations + 1):
        clusters = assign_clusters(distances, centroids)
        new_centroids = []
        for c, cluster in enumerate(clusters):
            # choose the tweet minimizing the cluster's squared error
            best = centroids[c]
            best_cost = sum(distances[best][j] for j in cluster)
            for candidate in cluster:
                cost = sum(distances[candidate][j] for j in cluster)
                if cost < best_cost - 1e-12:
                    best, best_cost = candidate, cost
            new_centroids.append(best)
        if new_centroids == centroids:
            return clusters, centroids, iteration, True
        centroids = new_centroids
    return assign_clusters(distances, centroids), centroids, max_iterations, False


def calculate_sse(clusters, centroids, distances):
    return sum(distances[centroids[c]][i]
               for c, cluster in enumerate(clusters) for i in cluster)


def main():
    tweets = load_tweets(Path(__file__).with_name("cnnhealth.txt"))

    cleaned_tweets = []

    for tweet in tweets:
        cleaned = preprocess_tweet(tweet)
        if cleaned is not None:
            cleaned_tweets.append(cleaned)

    print("Total tweets:", len(tweets))
    print("Cleaned tweets:", len(cleaned_tweets))

    print("\nFirst 5 cleaned tweets:")
    for tweet in cleaned_tweets[:5]:
        print(tweet)

    word_sets = [set(tweet.split()) for tweet in cleaned_tweets]
    distances = build_distances(word_sets)
    for k in [5, 10, 15, 20, 25]:
        clusters, centroids, iterations, converged = kmeans(distances, k)
        sse = calculate_sse(clusters, centroids, distances)
        assert sum(map(len, clusters)) == len(word_sets)
        print(f"\nK = {k}, SSE = {sse:.6f}, iterations = {iterations}, converged = {converged}", flush=True)
        for c, cluster in enumerate(clusters, 1):
            print(f"{c}: {len(cluster)} tweets", flush=True)


if __name__ == "__main__":
    main()

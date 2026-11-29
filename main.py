
import re
import random
from array import array
from pathlib import Path

# read one tweet record per line
def load_tweets(filename):
    with open(filename, "r", encoding="utf-8") as file:
        tweets = file.readlines()
    return tweets


def preprocess_tweet(tweet):
    # skip the tweet id and timestamp to get just the text
    parts = tweet.strip().split("|", 2)
    if len(parts) != 3:
        return None

    text = parts[2]

    # only remove @ at the start of a word so email addresses stay intact
    text = re.sub(r"(?<!\S)@\S+", "", text)

    # take out the hashtag symbol but keep the word
    text = text.replace("#", "")

    # remove links from the tweet
    text = re.sub(r"https?://\S+|www\.\S+", "", text)

    # make all the text lowercase
    text = text.lower()

    return text.strip()


# compare how many words the tweets share
def jaccard_distance(a, b):
    union = a | b
    if not union:
        # two empty word sets have no differences
        return 0.0
    return 1 - len(a & b) / len(union)


# compute each pair once and reuse the distances for every value of k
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
    # keep each center in its own cluster even when two centers tie
    owners = {tweet: c for c, tweet in enumerate(centroids)}
    for i, row in enumerate(distances):
        if i in owners:
            c = owners[i]
        else:
            c = min(range(len(centroids)), key=lambda c: row[centroids[c]])
        clusters[c].append(i)
    return clusters


def kmeans(distances, k, seed=42, max_iterations=100):
    # use a fixed seed so the starting tweets can be picked again
    centroids = random.Random(seed).sample(range(len(distances)), k)
    for iteration in range(1, max_iterations + 1):
        clusters = assign_clusters(distances, centroids)
        new_centroids = []
        for c, cluster in enumerate(clusters):
            # try each tweet as center and keep the one with the lowest error
            # start with current center so ties do not cause it to move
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
    # if we hit limit, use last set of centers for the final assignment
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

    # jaccard distance only depends on which words appear, so repeated words only count once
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

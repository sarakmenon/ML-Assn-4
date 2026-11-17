
import re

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


def main():
    tweets = load_tweets("cnnhealth.txt")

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


if __name__ == "__main__":
    main()

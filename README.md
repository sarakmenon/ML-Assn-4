# CS 4375 Assignment 4, Part II

**sxm220267 - Kunju Menon + ise220000 - Isioma Emordi**

This program clusters tweets from the CNN Health file in the UCI Health News in Twitter dataset. It runs the clustering for K = 5, 10, 15, 20, and 25.

## Files

- `main.py` loads and preprocesses the tweets, clusters them, and prints the results.
- `cnnhealth.txt` contains one tweet per line, with the tweet ID, timestamp, and text separated by `|`.

## Requirements and usage

Use Python 3. The program uses the standard-library modules `re`, `random`, `array`, and `pathlib`. No package installation or compilation is required.

Keep `main.py` and `cnnhealth.txt` in the same folder. Open a terminal in that folder and run the following command.

```bash
python main.py
```

## How it works

1. Read the dataset as UTF-8 and skip records missing the expected field separators. Remove the ID and timestamp, strip mentions and links, remove hashtag symbols while retaining the hashtag words, and lowercase the text.
2. Split each cleaned tweet on whitespace and convert it to a set of words. Compute and cache squared Jaccard distances between tweets for reuse across all five runs.
3. For each K, randomly select K distinct tweet records as initial centers using seed 42. Assign tweets to their nearest center, then choose the tweet in each cluster that minimizes the sum of squared Jaccard distances to its members. Repeat until the centers stop changing or the run reaches 100 iterations.

## Output

The program prints the input and cleaned tweet counts and previews the first five cleaned tweets. With the included dataset, both counts are 4,061. For each K, it prints the sum of squared errors (SSE), the iteration count, whether the run converged, and the number of tweets in each cluster. SSE is the sum of squared Jaccard distances from each tweet to its assigned center.

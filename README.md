# CS 4375 Assignment 4 - Part II, Steps 1 and 2

This part of the project loads the tweet dataset and cleans the tweets before they are used for clustering. So far, steps 1 and 2 are complete. Jaccard distance, k-means clustering, and the results for different values of k are still to be added.

## Files

- `main.py`: loads the dataset, cleans each tweet, and prints a preview.
- `cnnhealth.txt`: the selected data file from the UCI Health News in Twitter dataset. Each line contains a tweet id, timestamp, and tweet text separated by `|`.

## Requirements

The code uses Python 3 and the built-in `re` library for regular expressions. No extra packages need to be installed, and there is no compilation step.

## How to run

Keep `main.py` and `cnnhealth.txt` in the same folder. Open a terminal in that folder and run:

```bash
python main.py
```

## Step 1: Load the dataset

I chose `cnnhealth.txt` for this part of the assignment. The `load_tweets()` function opens the file using UTF-8 encoding and reads the lines into a list, with one tweet record per item.

## Step 2: Clean the tweets

The `preprocess_tweet()` function applies the required cleaning steps:

1. Split each record at the first two `|` separators and keep only the tweet text, removing the id and timestamp.
2. Remove mentions that start with `@`.
3. Remove `#` symbols while keeping the hashtag words.
4. Remove links starting with `http://`, `https://`, or `www.`.
5. Convert the text to lowercase and remove whitespace from the beginning and end.

Records that do not have all three fields are skipped. The cleaned tweets are kept in a list in memory; the program does not save a separate output file.

## Current output

The program prints the number of input tweets, the number of cleaned tweets, and the first five cleaned tweets so the preprocessing can be checked. Running it with the included dataset gives:

```text
Total tweets: 4061
Cleaned tweets: 4061
```

All 4,061 records had the expected three-field format and were included in the cleaned list. These cleaned strings are ready for the next part of the project, where they will need to be converted into word sets for Jaccard distance and clustering.

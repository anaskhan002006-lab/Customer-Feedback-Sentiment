
import pandas as pd
from collections import Counter
from wordcloud import STOPWORDS


def analyze_review_patterns(df: pd.DataFrame) -> dict:
    """
    Analyze common words and customer review patterns.
    """

    print("\n========== TEXT ANALYSIS ==========")

    stop_words = set(STOPWORDS)

    custom_stop_words = {
        "recipe", "recipes", "make", "made",
        "use", "used", "one", "would", "could",
        "also", "get", "got", "really", "just",
        "like", "love", "great", "good"
    }

    stop_words.update(custom_stop_words)

    words = []

    for review in df["cleaned_text"].dropna():

        review_words = review.lower().split()

        for word in review_words:

            cleaned_word = "".join(
                character for character in word
                if character.isalpha()
            )

            if (
                len(cleaned_word) > 2
                and cleaned_word not in stop_words
            ):
                words.append(cleaned_word)

    word_counts = Counter(words)

    top_words = pd.DataFrame(
        word_counts.most_common(20),
        columns=["Word", "Frequency"]
    )

    print("\nTop 20 frequently used words:")
    print(top_words.to_string(index=False))

    # Average review length
    df_copy = df.copy()

    df_copy["Review_Length"] = (
        df_copy["cleaned_text"].str.split().str.len()
    )

    average_review_length = round(
        df_copy["Review_Length"].mean(), 2
    )

    print(
        f"\nAverage review length: "
        f"{average_review_length} words"
    )

    return {
        "top_words": top_words,
        "word_counts": word_counts,
        "average_review_length": average_review_length,
    }

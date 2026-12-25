
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


def analyze_sentiment(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze customer review sentiment using VADER.
    """

    print("\n========== SENTIMENT ANALYSIS ==========")

    analyzer = SentimentIntensityAnalyzer()

    result_df = df.copy()

    # Calculate sentiment scores
    sentiment_scores = result_df["cleaned_text"].apply(
        analyzer.polarity_scores
    )

    result_df["Positive_Score"] = sentiment_scores.apply(
        lambda score: score["pos"]
    )

    result_df["Negative_Score"] = sentiment_scores.apply(
        lambda score: score["neg"]
    )

    result_df["Neutral_Score"] = sentiment_scores.apply(
        lambda score: score["neu"]
    )

    result_df["Compound_Score"] = sentiment_scores.apply(
        lambda score: score["compound"]
    )

    # Classify sentiment from review text
    def classify_sentiment(score):
        if score >= 0.05:
            return "Positive"
        elif score <= -0.05:
            return "Negative"
        else:
            return "Neutral"

    result_df["Text_Sentiment"] = (
        result_df["Compound_Score"].apply(classify_sentiment)
    )

    # Classify sentiment from customer ratings
    def classify_rating(rating):
        if rating == 0:
            return "Unrated"
        elif rating <= 2:
            return "Negative"
        elif rating == 3:
            return "Neutral"
        else:
            return "Positive"

    result_df["Rating_Sentiment"] = (
        result_df["stars"].apply(classify_rating)
    )

    print("\nText sentiment analysis completed!")

    print("\nText sentiment distribution:")
    print(result_df["Text_Sentiment"].value_counts())

    print("\nRating-based sentiment distribution:")
    print(result_df["Rating_Sentiment"].value_counts())

    return result_df

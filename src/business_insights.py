
import pandas as pd


def generate_business_insights(
    df: pd.DataFrame,
    text_analysis: dict
) -> list:
    """
    Generate business insights from customer feedback.
    """

    print("\n========== BUSINESS INSIGHTS ==========")

    insights = []

    # Text sentiment distribution
    sentiment_counts = (
        df["Text_Sentiment"].value_counts()
    )

    total_reviews = len(df)

    for sentiment in ["Positive", "Neutral", "Negative"]:

        count = int(sentiment_counts.get(sentiment, 0))

        percentage = (
            count / total_reviews * 100
            if total_reviews else 0
        )

        insights.append(
            f"{sentiment} reviews: {count:,} "
            f"({percentage:.2f}% of analyzed reviews)."
        )

    # Rating-based positive percentage
    rated_df = df[df["Rating_Sentiment"] != "Unrated"]

    if not rated_df.empty:

        positive_percentage = (
            rated_df["Rating_Sentiment"]
            .eq("Positive")
            .mean() * 100
        )

        negative_percentage = (
            rated_df["Rating_Sentiment"]
            .eq("Negative")
            .mean() * 100
        )

        insights.append(
            f"{positive_percentage:.2f}% of rated reviews "
            "received 4 or 5 stars."
        )

        insights.append(
            f"{negative_percentage:.2f}% of rated reviews "
            "received 1 or 2 stars."
        )

    # Average review length
    average_length = text_analysis[
        "average_review_length"
    ]

    insights.append(
        f"Average customer review length is "
        f"{average_length:.2f} words."
    )

    # Frequently mentioned words
    top_words = text_analysis["top_words"]

    if not top_words.empty:

        common_words = top_words.head(5)["Word"].tolist()

        insights.append(
            "Frequently mentioned customer words: "
            + ", ".join(common_words)
            + "."
        )

    # Text and rating disagreement
    agreement = (
        df["Text_Sentiment"]
        == df["Rating_Sentiment"]
    ).mean() * 100

    insights.append(
        f"Text sentiment and rating sentiment agree "
        f"for {agreement:.2f}% of all reviews."
    )

    return insights


def display_business_insights(insights: list) -> None:
    """Display generated business insights."""

    print("\n========== KEY BUSINESS INSIGHTS ==========")

    for number, insight in enumerate(insights, start=1):

        print(f"{number}. {insight}")

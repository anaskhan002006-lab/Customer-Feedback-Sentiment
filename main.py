
from pathlib import Path
import pandas as pd

from src.data_loader import (
    load_dataset,
    display_dataset_overview
)

from src.data_cleaning import clean_dataset

from src.sentiment_analysis import analyze_sentiment

from src.text_analysis import analyze_review_patterns

from src.visualization import (
    plot_sentiment_distribution,
    plot_rating_sentiment,
    plot_sentiment_comparison,
    plot_wordcloud,
    plot_rating_distribution
)

from src.business_insights import (
    generate_business_insights,
    display_business_insights
)


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = (
    BASE_DIR / "data" / "recipe_reviews.csv"
)

OUTPUT_DIR = BASE_DIR / "outputs"

CHARTS_DIR = OUTPUT_DIR / "charts"

REPORTS_DIR = OUTPUT_DIR / "reports"


# ==========================================
# DIRECTORY SETUP
# ==========================================

def create_output_directories():

    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# SAVE REPORTS
# ==========================================

def save_analysis_reports(
    df,
    text_analysis,
    insights
):

    # Save analyzed customer reviews
    df.to_csv(
        REPORTS_DIR / "analyzed_customer_reviews.csv",
        index=False
    )

    # Save sentiment distribution
    sentiment_summary = (
        df["Text_Sentiment"]
        .value_counts()
        .rename_axis("Sentiment")
        .reset_index(name="Review_Count")
    )

    sentiment_summary.to_csv(
        REPORTS_DIR / "sentiment_summary.csv",
        index=False
    )

    # Save frequently used words
    text_analysis["top_words"].to_csv(
        REPORTS_DIR / "top_customer_words.csv",
        index=False
    )

    # Save business insights
    with open(
        REPORTS_DIR / "business_insights.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            "CUSTOMER FEEDBACK SENTIMENT ANALYSIS\n"
        )

        file.write("=" * 45 + "\n\n")

        for number, insight in enumerate(
            insights,
            start=1
        ):

            file.write(
                f"{number}. {insight}\n\n"
            )

    print("\nAll analysis reports saved successfully!")


# ==========================================
# MAIN EXECUTION
# ==========================================

def main():

    print("\n" + "=" * 60)

    print(
        "       CUSTOMER FEEDBACK SENTIMENT ANALYSIS"
    )

    print("=" * 60)

    try:

        # Step 1: Create output folders
        print("\n[1/7] PREPARING PROJECT DIRECTORIES")

        create_output_directories()

        # Step 2: Load dataset
        print("\n[2/7] LOADING CUSTOMER REVIEWS")

        df = load_dataset(DATA_PATH)

        display_dataset_overview(df)

        # Step 3: Clean dataset
        print("\n[3/7] CLEANING CUSTOMER REVIEWS")

        cleaned_df = clean_dataset(df)

        # Step 4: Perform sentiment analysis
        print("\n[4/7] PERFORMING SENTIMENT ANALYSIS")

        analyzed_df = analyze_sentiment(cleaned_df)

        # Step 5: Analyze review patterns
        print("\n[5/7] ANALYZING CUSTOMER FEEDBACK")

        text_analysis = analyze_review_patterns(
            analyzed_df
        )

        # Step 6: Generate visualizations
        print("\n[6/7] GENERATING VISUALIZATIONS")

        plot_sentiment_distribution(
            analyzed_df,
            CHARTS_DIR
        )

        plot_rating_sentiment(
            analyzed_df,
            CHARTS_DIR
        )

        plot_sentiment_comparison(
            analyzed_df,
            CHARTS_DIR
        )

        plot_wordcloud(
            text_analysis["word_counts"],
            CHARTS_DIR
        )

        plot_rating_distribution(
            analyzed_df,
            CHARTS_DIR
        )

        # Step 7: Generate business insights
        print("\n[7/7] GENERATING BUSINESS INSIGHTS")

        insights = generate_business_insights(
            analyzed_df,
            text_analysis
        )

        display_business_insights(insights)

        # Save all reports
        save_analysis_reports(
            analyzed_df,
            text_analysis,
            insights
        )

        print("\n" + "=" * 60)

        print(
            "       PROJECT EXECUTED SUCCESSFULLY!"
        )

        print("=" * 60)

        print(f"\nCharts directory: {CHARTS_DIR}")
        print(f"Reports directory: {REPORTS_DIR}")

    except FileNotFoundError as error:

        print(f"\nFILE ERROR: {error}")

    except (ValueError, KeyError) as error:

        print(f"\nDATA ERROR: {error}")

    except Exception as error:

        print(
            f"\nUNEXPECTED ERROR: "
            f"{type(error).__name__}: {error}"
        )


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()


from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from wordcloud import WordCloud


# Visual theme
BG = "#17152B"
PANEL = "#24213D"
PURPLE = "#A78BFA"
CORAL = "#FB7185"
TEAL = "#5EEAD4"
WHITE = "#F8FAFC"
MUTED = "#B8B5CC"


def setup_plot_style():
    """Configure the visualization theme."""

    sns.set_theme(style="darkgrid")

    plt.rcParams.update({
        "figure.facecolor": BG,
        "axes.facecolor": PANEL,
        "axes.edgecolor": PANEL,
        "axes.labelcolor": WHITE,
        "text.color": WHITE,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.titleweight": "bold",
        "font.family": "DejaVu Sans",
    })


def save_chart(fig, filename, output_dir):
    """Save a chart to the output directory."""

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    fig.savefig(
        output_dir / filename,
        dpi=300,
        bbox_inches="tight",
        facecolor=fig.get_facecolor()
    )

    plt.close(fig)

    print(f"Chart saved: {filename}")


def plot_sentiment_distribution(df, output_dir):
    """Plot text-based sentiment distribution."""

    setup_plot_style()

    counts = (
        df["Text_Sentiment"]
        .value_counts()
        .reindex(["Positive", "Neutral", "Negative"])
        .fillna(0)
    )

    fig, ax = plt.subplots(figsize=(9, 6))

    bars = ax.bar(
        counts.index,
        counts.values,
        color=[TEAL, PURPLE, CORAL],
        width=0.55
    )

    ax.set_title(
        "Customer Sentiment Distribution",
        fontsize=17,
        pad=18
    )

    ax.set_ylabel("Number of Reviews")

    ax.bar_label(
        bars,
        padding=5,
        color=WHITE,
        fontsize=10
    )

    save_chart(
        fig,
        "sentiment_distribution.png",
        output_dir
    )


def plot_rating_sentiment(df, output_dir):
    """Compare rating-based sentiment."""

    setup_plot_style()

    counts = (
        df["Rating_Sentiment"]
        .value_counts()
        .reindex(
            ["Positive", "Neutral", "Negative", "Unrated"]
        )
        .fillna(0)
    )

    fig, ax = plt.subplots(figsize=(9, 6))

    ax.pie(
        counts.values,
        labels=counts.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=[TEAL, PURPLE, CORAL, "#64748B"],
        textprops={"color": WHITE}
    )

    ax.set_title(
        "Rating-Based Sentiment Breakdown",
        fontsize=16,
        pad=18
    )

    save_chart(
        fig,
        "rating_sentiment_breakdown.png",
        output_dir
    )


def plot_sentiment_comparison(df, output_dir):
    """Compare text sentiment and rating sentiment."""

    setup_plot_style()

    comparison = pd.crosstab(
        df["Rating_Sentiment"],
        df["Text_Sentiment"],
        normalize="index"
    ) * 100

    fig, ax = plt.subplots(figsize=(9, 6))

    sns.heatmap(
        comparison,
        annot=True,
        fmt=".1f",
        cmap="mako",
        linewidths=0.5,
        ax=ax,
        cbar_kws={"label": "Percentage"}
    )

    ax.set_title(
        "Text vs Rating Sentiment",
        fontsize=16,
        pad=18
    )

    ax.set_xlabel("Text Sentiment")
    ax.set_ylabel("Rating Sentiment")

    save_chart(
        fig,
        "sentiment_comparison_heatmap.png",
        output_dir
    )


def plot_wordcloud(word_counts, output_dir):
    """Generate a word cloud from customer reviews."""

    setup_plot_style()

    if not word_counts:
        print("No words available for word cloud.")
        return

    cloud = WordCloud(
        width=1200,
        height=650,
        background_color=BG,
        colormap="magma",
        max_words=100,
        collocations=False
    ).generate_from_frequencies(word_counts)

    fig, ax = plt.subplots(figsize=(12, 7))

    ax.imshow(cloud, interpolation="bilinear")
    ax.axis("off")

    ax.set_title(
        "Most Frequently Used Customer Words",
        fontsize=17,
        pad=15
    )

    save_chart(
        fig,
        "customer_review_wordcloud.png",
        output_dir
    )


def plot_rating_distribution(df, output_dir):
    """Plot customer star-rating distribution."""

    setup_plot_style()

    counts = (
        df["stars"]
        .value_counts()
        .sort_index()
    )

    fig, ax = plt.subplots(figsize=(9, 6))

    bars = ax.bar(
        counts.index.astype(str),
        counts.values,
        color=PURPLE,
        width=0.6
    )

    ax.set_title(
        "Customer Star Rating Distribution",
        fontsize=16,
        pad=18
    )

    ax.set_xlabel("Star Rating")
    ax.set_ylabel("Number of Reviews")

    ax.bar_label(
        bars,
        padding=4,
        color=WHITE
    )

    save_chart(
        fig,
        "rating_distribution.png",
        output_dir
    )

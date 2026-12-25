# Customer Feedback Sentiment Analysis

A Python-based Natural Language Processing (NLP) project that analyzes customer reviews, identifies sentiment patterns, and generates actionable business insights.

## Internship Details

- **Organization:** CODTECH IT Solutions Pvt. Ltd.
- **Internship Role:** Data Analytics Intern
- **Intern ID:** CIS1288
- **Project:** Project 3 of 4
- **Author:** Anas Khan

## Project Overview

This project analyzes customer feedback using text-based sentiment analysis and rating-based classification.

The objective is to understand customer opinions, identify frequently discussed topics, compare written feedback with star ratings, and generate useful business insights.

## Objectives

- Analyze customer reviews using NLP techniques.
- Classify reviews into positive, negative, and neutral sentiments.
- Compare text sentiment with customer star ratings.
- Identify frequently used words in customer feedback.
- Generate visualizations and automated analytical reports.

## Dataset

**Dataset:** Recipe Reviews and User Feedback

**Source:** UCI Machine Learning Repository

The dataset contains 18,182 original records and 15 columns, including customer reviews, star ratings, recipe information, and user feedback.

Dataset link: https://archive.ics.uci.edu/dataset/911/recipe+reviews+and+user+feedback+dataset

### Dataset Attribution

Authors: Amir Ali, Stanislaw Matuszewski, and Jacek Czupyt (2023).

License: Creative Commons Attribution 4.0 International (CC BY 4.0).

DOI: https://doi.org/10.24432/C5FG95

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VADER Sentiment Analysis
- WordCloud

## Sentiment Analysis Methodology

### 1. Text-Based Sentiment

VADER calculates sentiment scores from customer review text.

- Compound score ≥ 0.05: Positive
- Compound score ≤ -0.05: Negative
- Otherwise: Neutral

### 2. Rating-Based Sentiment

Customer star ratings are classified as:

- 1–2 stars: Negative
- 3 stars: Neutral
- 4–5 stars: Positive
- 0 stars: Unrated

### 3. Text Preprocessing

- Missing review removal
- HTML entity decoding
- Text normalization
- Duplicate removal
- Rating validation

## Key Analysis Performed

- Customer sentiment distribution
- Star-rating distribution
- Text versus rating sentiment comparison
- Frequently used customer words
- Average review length
- Automated business insights

## Visualizations

The project generates five charts:

1. Customer Sentiment Distribution
2. Rating-Based Sentiment Breakdown
3. Text vs Rating Sentiment Heatmap
4. Customer Review Word Cloud
5. Customer Star Rating Distribution

## Project Structure

```text
Customer-Feedback-Sentiment/
│
├── data/
│   └── recipe_reviews.csv
│
├── outputs/
│   ├── charts/
│   └── reports/
│
├── screenshots/
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── sentiment_analysis.py
│   ├── text_analysis.py
│   ├── visualization.py
│   └── business_insights.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Generated Reports

- `analyzed_customer_reviews.csv`
- `sentiment_summary.csv`
- `top_customer_words.csv`
- `business_insights.txt`

## How to Run the Project

Clone the repository:

```bash
git clone https://github.com/anaskhan002006-lab/Customer-Feedback-Sentiment.git
```

Navigate to the project directory:

```bash
cd Customer-Feedback-Sentiment
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Key Finding

The analysis identified a substantial difference between some customers' written review sentiment and their star ratings. This highlights why businesses should consider both written feedback and numerical ratings when evaluating customer satisfaction.

## Author

**Anas Khan**

GitHub: https://github.com/anaskhan002006-lab



# Sentiment Analysis – CodeAlpha Internship

## Project Overview

This project performs sentiment analysis on customer product reviews using Natural Language Processing (NLP).

The objective is to identify whether customer reviews express positive, negative, or neutral opinions and understand the overall sentiment patterns.

## Dataset

- Dataset: Product Reviews Sentiment Dataset
- Original Records: 7,000
- Unique Reviews: 320
- Columns: Review and Category
- Missing Values: 0

The dataset contains four review categories:
- Product Feedback
- Customer Service
- Operational Issues
- Fraud and Scam

Duplicate records were removed before analysis.

## Technologies Used

- Python
- Pandas
- TextBlob
- Matplotlib
- Seaborn
- WordCloud
- Natural Language Processing (NLP)

## Project Workflow

1. Imported the customer review dataset.
2. Explored the dataset structure.
3. Identified and removed duplicate records.
4. Calculated sentiment polarity using TextBlob.
5. Classified reviews into Positive, Negative, and Neutral.
6. Generated visualizations to understand sentiment patterns.
7. Exported the sentiment analysis results.

## Sentiment Analysis Results

| Sentiment | Reviews | Percentage |
|---|---:|---:|
| Positive | 189 | 59.06% |
| Neutral | 101 | 31.56% |
| Negative | 30 | 9.38% |

Average Polarity Score: 0.2505

## Visualizations

The project generates:

- Sentiment Distribution Pie Chart
- Sentiment Count Bar Chart
- Sentiment Distribution by Category
- Customer Review Word Cloud

All charts are saved in the `visualizations` folder.

## Project Structure

Task_4_Sentiment_Analysis/
│
├── dataset.csv
├── cleaned_dataset.csv
├── sentiment_analysis.py
├── visualize_sentiment.py
├── sentiment_results.csv
├── requirements.txt
├── README.md
│
└── visualizations/
    ├── sentiment_pie_chart.png
    ├── sentiment_bar_chart.png
    ├── sentiment_by_category.png
    └── review_wordcloud.png

## How to Run

Install the required libraries:

pip install -r requirements.txt

Run sentiment analysis:

python sentiment_analysis.py

Generate visualizations:

python visualize_sentiment.py

## Conclusion

The sentiment analysis identified an overall positive sentiment tendency among the unique customer reviews.

Approximately 59.06% of reviews were classified as positive, 31.56% as neutral, and 9.38% as negative.

This project demonstrates how Natural Language Processing can be used to analyze customer feedback and identify sentiment patterns.

## Limitations

- The original dataset contained many repeated reviews, leaving 320 unique reviews after deduplication.
- Sentiment classifications were generated using TextBlob and were not manually validated.
- Automated polarity scores may not fully understand sarcasm, context, or complex expressions.

## Internship

CodeAlpha – Data Analytics Internship

### Task 4: Sentiment Analysis
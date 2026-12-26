import pandas as pd
from textblob import TextBlob

# Load cleaned dataset
df = pd.read_csv("cleaned_dataset.csv")

# Function to calculate sentiment polarity
def get_sentiment(text):
    polarity = TextBlob(str(text)).sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return pd.Series([polarity, sentiment])

# Apply sentiment analysis
df[["Polarity", "Sentiment"]] = df["review"].apply(get_sentiment)

# Display results
print("Sentiment Analysis Results:")
print(df[["review", "category", "Polarity", "Sentiment"]].head(10))

# Sentiment distribution
print("\nSentiment Distribution:")
print(df["Sentiment"].value_counts())

# Sentiment percentages
print("\nSentiment Percentage:")
print(df["Sentiment"].value_counts(normalize=True) * 100)

# Average polarity
print("\nAverage Polarity Score:", df["Polarity"].mean())

# Save results
df.to_csv("sentiment_results.csv", index=False)

print("\nSentiment analysis completed successfully!")
print("Results saved to sentiment_results.csv")
# Additional Business Insights

print("\n========== FINAL SENTIMENT INSIGHTS ==========")

# Overall sentiment
overall_sentiment = df["Sentiment"].value_counts()

print("\nMost Common Sentiment:",
      overall_sentiment.idxmax())

# Category-wise sentiment
print("\nCategory-wise Sentiment:")
category_sentiment = pd.crosstab(
    df["category"],
    df["Sentiment"]
)

print(category_sentiment)

# Average polarity by category
print("\nAverage Polarity by Category:")
print(df.groupby("category")["Polarity"].mean().round(3))

# Most positive reviews
print("\nTop 5 Positive Reviews:")
print(
    df.nlargest(5, "Polarity")[["review", "Polarity"]]
)

# Most negative reviews
print("\nTop 5 Negative Reviews:")
print(
    df.nsmallest(5, "Polarity")[["review", "Polarity"]]
)

print("\n==============================================")
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud, STOPWORDS

# Load sentiment results
df = pd.read_csv("sentiment_results.csv")

# Set visualization style
sns.set_theme(style="whitegrid")

# Create visualization folder
import os
os.makedirs("visualizations", exist_ok=True)

# 1. Sentiment Distribution - Pie Chart
plt.figure(figsize=(8, 6))

sentiment_counts = df["Sentiment"].value_counts()

plt.pie(
    sentiment_counts,
    labels=sentiment_counts.index,
    autopct="%1.1f%%",
    startangle=140
)

plt.title("Sentiment Distribution")
plt.savefig("visualizations/sentiment_pie_chart.png",
            bbox_inches="tight")
plt.show()


# 2. Sentiment Count - Bar Chart
plt.figure(figsize=(8, 6))

sns.countplot(
    data=df,
    x="Sentiment",
    hue="Sentiment",
    order=["Positive", "Neutral", "Negative"],
    palette="Set2",
    legend=False
)

plt.title("Sentiment Count Analysis")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")

plt.savefig("visualizations/sentiment_bar_chart.png",
            bbox_inches="tight")
plt.show()


# 3. Sentiment by Category
plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    x="category",
    hue="Sentiment",
    palette="Set2"
)

plt.title("Sentiment Distribution by Category")
plt.xlabel("Review Category")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=20)
plt.legend(title="Sentiment")

plt.tight_layout()

plt.savefig("visualizations/sentiment_by_category.png",
            bbox_inches="tight")
plt.show()


# 4. Word Cloud
text = " ".join(df["review"].dropna().astype(str))

wordcloud = WordCloud(
    width=1200,
    height=600,
    background_color="white",
    stopwords=STOPWORDS,
    colormap="viridis"
).generate(text)

plt.figure(figsize=(12, 6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Most Frequent Words in Customer Reviews")

plt.savefig("visualizations/review_wordcloud.png",
            bbox_inches="tight")
plt.show()


print("All visualizations generated successfully!")
print("Check the visualizations folder.")
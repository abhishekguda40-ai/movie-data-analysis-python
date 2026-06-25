import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
url = "https://raw.githubusercontent.com/danielgrijalva/movie-stats/master/movies.csv"
df = pd.read_csv(url)

print("Dataset loaded!")
print("Shape:", df.shape)

# Chart 1 - Top 10 Genres by Count
plt.figure(figsize=(10,6))
df['genre'].value_counts().head(10).plot(kind='bar', color='steelblue')
plt.title('Top 10 Movie Genres')
plt.xlabel('Genre')
plt.ylabel('Number of Movies')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('genre_chart.png')
plt.show()

# Chart 2 - Average Score by Genre
plt.figure(figsize=(10,6))
df.groupby('genre')['score'].mean().sort_values(ascending=False).head(10).plot(kind='bar', color='coral')
plt.title('Average IMDb Score by Genre')
plt.xlabel('Genre')
plt.ylabel('Average Score')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('score_chart.png')
plt.show()

# Chart 3 - Movies Released per Year
plt.figure(figsize=(10,6))
df['year'].value_counts().sort_index().plot(kind='line', color='green')
plt.title('Movies Released per Year')
plt.xlabel('Year')
plt.ylabel('Number of Movies')
plt.tight_layout()
plt.savefig('year_chart.png')
plt.show()

print("Analysis complete!")
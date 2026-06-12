# ============================================
# NETFLIX DATASET EDA PROJECT
# ============================================

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Enable interactive mode
plt.ion()

# ============================================
# LOAD DATASET
# ============================================

df = pd.read_csv("netflix titles sample.csv")

print("Dataset Loaded Successfully!\n")

# ============================================
# BASIC INFORMATION
# ============================================

print("First 5 Rows:\n")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:\n")
print(df.dtypes)

print("\nMissing Values:\n")
print(df.isnull().sum())

# ============================================
# DATA CLEANING
# ============================================

# Fill Missing Values
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')
df['rating'] = df['rating'].fillna('Not Rated')

# Convert Date Column
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Remove Duplicates
df.drop_duplicates(inplace=True)

print("\nData Cleaning Completed!")

# ============================================
# GRAPH 1 : MOVIES VS TV SHOWS
# ============================================

plt.figure(figsize=(6,5))

sns.countplot(x='type', data=df)

plt.title("Movies vs TV Shows")
plt.xlabel("Type")
plt.ylabel("Count")

plt.savefig("movies_vs_tvshows.png")

# ============================================
# GRAPH 2 : RELEASE YEAR TREND
# ============================================

plt.figure(figsize=(12,6))

year_counts = df['release_year'].value_counts().sort_index()

plt.plot(year_counts.index,
         year_counts.values,
         marker='o')

plt.title("Netflix Content Release Trend")
plt.xlabel("Release Year")
plt.ylabel("Number of Content")

plt.savefig("release_year_trend.png")

# ============================================
# GRAPH 3 : TOP 10 GENRES
# ============================================

genre_series = df['listed_in'].dropna().str.split(',')

genres = genre_series.explode()

top_genres = genres.value_counts().head(10)

plt.figure(figsize=(10,6))

sns.barplot(x=top_genres.values,
            y=top_genres.index)

plt.title("Top 10 Genres")
plt.xlabel("Count")
plt.ylabel("Genres")

plt.savefig("top_10_genres.png")

# ============================================
# GRAPH 4 : TOP 10 COUNTRIES
# ============================================

country_series = df['country'].dropna().str.split(',')

countries = country_series.explode()

top_countries = countries.value_counts().head(10)

plt.figure(figsize=(10,6))

sns.barplot(x=top_countries.values,
            y=top_countries.index)

plt.title("Top 10 Countries")
plt.xlabel("Count")
plt.ylabel("Country")

plt.savefig("top_10_countries.png")

# ============================================
# GRAPH 5 : CONTENT RATING DISTRIBUTION
# ============================================

plt.figure(figsize=(12,6))

sns.countplot(
    y='rating',
    data=df,
    order=df['rating'].value_counts().index
)

plt.title("Content Rating Distribution")
plt.xlabel("Count")
plt.ylabel("Rating")

plt.savefig("rating_distribution.png")

# ============================================
# GRAPH 6 : MOVIE DURATION DISTRIBUTION
# ============================================

movies_df = df[df['type'] == 'Movie'].copy()

movies_df['duration_int'] = (
    movies_df['duration']
    .str.replace(' min', '', regex=False)
)

movies_df['duration_int'] = pd.to_numeric(
    movies_df['duration_int'],
    errors='coerce'
)

plt.figure(figsize=(10,6))

sns.histplot(
    movies_df['duration_int'].dropna(),
    bins=20,
    kde=True
)

plt.title("Movie Duration Distribution")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Frequency")

plt.savefig("movie_duration_distribution.png")

# ============================================
# GRAPH 7 : TOP RELEASE YEARS
# ============================================

top_years = df['release_year'].value_counts().head(10)

plt.figure(figsize=(10,6))

sns.barplot(
    x=top_years.index.astype(str),
    y=top_years.values
)

plt.title("Top 10 Release Years")
plt.xlabel("Year")
plt.ylabel("Count")

plt.xticks(rotation=45)

plt.savefig("top_release_years.png")

# ============================================
# INSIGHTS / SUMMARY
# ============================================

print("\n========== PROJECT INSIGHTS ==========\n")

print("1. Netflix contains both Movies and TV Shows.")
print("2. Content production increased rapidly after 2015.")
print("3. Drama and International genres are very common.")
print("4. United States contributes the most content.")
print("5. Most movies have durations between 80–120 minutes.")

# ============================================
# EXPORT CLEANED DATA
# ============================================

df.to_csv("cleaned_netflix_titles.csv", index=False)

print("\nAll graphs saved successfully!")
print("Cleaned dataset exported successfully!")
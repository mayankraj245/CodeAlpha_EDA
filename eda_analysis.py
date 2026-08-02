import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("netflix_titles.csv")
print(df.head())
print("\n--- DATASET SHAPE---")
print(df.shape)
print("\n--- COLUMN NAMES---")
print(df.columns)
print("\n--- DATA TYPES---")
print(df.dtypes)
print("\n--- MISSING VALUES---")
print(df.isnull().sum())
print("\n--- DUPLICATE ROWS---")
print(df.duplicated().sum())
print("\n--- MOVIES VS TV SHOWS---")
print(df['type'].value_counts())
print("\n--- TOP 10 COUNTRIES WITH MOST CONTENT---")
print(df['country'].value_counts().head(10))
print("\n--- TOP 10 RELEASE YEARS---")
print(df['release_year'].value_counts().head(10))
year_counts = df['release_year'].value_counts().sort_index()
plt.figure(figsize=(10, 5))
plt.bar(year_counts.index, year_counts.values)
plt.title("Netflix Content Release by Year ")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.show()

type_counts = df['type'].value_counts()
plt.figure(figsize=(6, 4))
plt.bar(type_counts.index, type_counts.values)
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.show()

movies = df[df['type'] == 'Movie'].copy()
movies["duration_min"]=(movies["duration"].str.replace("min","", regex=False))
movies["duration_min"]=pd.to_numeric(movies["duration_min"], errors="coerce")
print("\n--- MOVIES DURATION STATISTICS---")
print(movies["duration_min"].describe())

Q1 = movies["duration_min"].quantile(0.25)
Q3 = movies["duration_min"].quantile(0.75)
IQR = Q3 - Q1
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR
outliers = movies[(movies["duration_min"] < lower_limit) | (movies["duration_min"] > upper_limit)]
print("\n--- OUTLIERS IN MOVIES DURATION---")
print("Number of outliers:",len(outliers))
print(outliers[["title", "duration_min"].head(10)])

plt.figure(figsize=(8, 5))
plt.boxplot(movies["duration_min"].dropna(), vert=False)
plt.title("Distribution of Movie Durations")
plt.xlabel("Duration (Minutes)")
plt.show()

movie_count = (df["type"] == "Movie").sum()
tv_count = (df["type"] == "TV Show").sum()
print("\n--- HYPOTHESIS TESTING ---")
print("Number of Movies:", movie_count)
print("Number of TV Shows:", tv_count)
if movie_count > tv_count:
    print("Conclusion: The hypothesis is supported.")
    print("Movies are more common than TV Shows in this dataset.")
else:
    print("Conclusion: The hypothesis is not supported.")
print("\n--- MISSING VALUES PERCENTAGE ---")
missing_percentage = (df.isnull().sum() / len(df) * 100)
print(missing_percentage.sort_values(ascending=False))
print("\n========== FINAL EDA SUMMARY ==========")

print("Total records:", len(df))
print("Total columns:", len(df.columns))

print("Movies:", movie_count)
print("TV Shows:", tv_count)

print(
    "Most common content type:",
    df["type"].value_counts().idxmax()
)

print(
    "Most common release year:",
    df["release_year"].value_counts().idxmax()
)

print(
    "Most common country:",
    df["country"].value_counts().idxmax()
)

print(
    "Columns containing missing values:",
    (df.isnull().sum() > 0).sum()
)

print("Movie duration outliers detected:", len(outliers))
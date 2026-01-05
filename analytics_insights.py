import pandas as pd
from sklearn.preprocessing import LabelEncoder
import seaborn as sns
import matplotlib.pyplot as plt

# Load the pre-processed feature set
df = pd.read_csv('preprocessed_feature_set.csv')
print("Loaded pre-processed data. Shape:", df.shape)

# Task 3.1: Frequency of specific skills across tracks
specific_skills = ["Data Analytics", "Programming and Coding"]
print("\nTask 3.1: Frequency of specific skills across tracks")
for skill in specific_skills:
    freq = df[df['skill'] == skill]['track'].value_counts()
    print(f"Frequency of '{skill}' across tracks:\n{freq}\n")

# Task 3.2: Trends and correlations
avg_prof_sector = df.groupby('sector')['proficiency_level'].mean().sort_values()
print("Average proficiency level per sector:\n", avg_prof_sector)

# Encode categorical columns
le = LabelEncoder()
df['sector_encoded'] = le.fit_transform(df['sector'])
df['track_encoded'] = le.fit_transform(df['track'])

# Correlation calculations

corr_sector_prof = df[['sector_encoded', 'proficiency_level']].corr()
corr_track_prof = df[['track_encoded', 'proficiency_level']].corr()

# Heatmap 1: Sector vs Proficiency

plt.figure(figsize=(5, 4))
sns.heatmap(
    corr_sector_prof,
    annot=True,
    cmap='coolwarm',
    fmt=".2f",
    linewidths=0.5
)
plt.title("Correlation Heatmap: Sector vs Proficiency Level")
plt.tight_layout()
plt.savefig("sector_proficiency_heatmap.png", dpi=300)
plt.show()

# Heatmap 2: Track vs Proficiency

plt.figure(figsize=(5, 4))
sns.heatmap(
    corr_track_prof,
    annot=True,
    cmap='coolwarm',
    fmt=".2f",
    linewidths=0.5
)
plt.title("Correlation Heatmap: Track vs Proficiency Level")
plt.tight_layout()
plt.savefig("track_proficiency_heatmap.png", dpi=300)
plt.show()

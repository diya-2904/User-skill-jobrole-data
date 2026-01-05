import pandas as pd
import matplotlib.pyplot as plt

# Load Pre-Processed Data
df = pd.read_csv('preprocessed_feature_set.csv')
print("Loaded pre-processed data for visualization.")

# Task 4.1: Star Schema
star_schema = """
Star Schema Design for Skills Data:

Fact Table: Skills_Fact
- Fact Keys: jobrole_id, sector_id, skill_id, track_id
- Measures: proficiency_level

Dimension Table: Jobrole_Dim
- jobrole_id (PK)
- jobrole_name

Dimension Table: Sector_Dim
- sector_id (PK)
- sector_name

Dimension Table: Skill_Dim
- skill_id (PK)
- skill_name
- type

Dimension Table: Track_Dim
- track_id (PK)
- track_name
"""

with open('star_schema_design.txt', 'w') as f:
    f.write(star_schema)
print("Star schema saved as 'star_schema_design.txt'")

# Task 4.2: Prepare Data

top_10_skills = df['skill'].value_counts().head(10)
avg_prof_sector = df.groupby('sector')['proficiency_level'].mean().sort_values()
avg_prof_track = df.groupby('track')['proficiency_level'].mean()
skill_track_counts = pd.crosstab(df['track'], df['skill'])[top_10_skills.index]

# Reduce tracks for stacked bar readability
top_tracks = df['track'].value_counts().head(5).index
skill_track_counts_top = skill_track_counts.loc[top_tracks]

# Task 4.3: Create Dashboard
fig, axes = plt.subplots(2, 2, figsize=(20, 16))
fig.suptitle("Skills Analytics Dashboard", fontsize=22, fontweight='bold')

# Top 10 Skills (Horizontal Bar)
top_10_skills.plot(kind='barh', ax=axes[0,0], color='steelblue')
axes[0,0].invert_yaxis()
axes[0,0].set_title("Top 10 Most In-Demand Skills", fontsize=16)
axes[0,0].set_xlabel("Count")
axes[0,0].set_ylabel("Skill")

#  Average Proficiency by Sector (Horizontal Bar)
avg_prof_sector.plot(kind='barh', ax=axes[0,1], color='skyblue')
axes[0,1].invert_yaxis()
axes[0,1].set_title("Average Proficiency by Sector", fontsize=16)
axes[0,1].set_xlabel("Average Proficiency")
axes[0,1].set_ylabel("Sector")

#  Average Proficiency by Track (Line Chart)
avg_prof_track.plot(kind='line', marker='o', ax=axes[1,0])
axes[1,0].set_title("Average Proficiency by Track", fontsize=16)
axes[1,0].set_xlabel("Track")
axes[1,0].set_ylabel("Proficiency")
axes[1,0].tick_params(axis='x', rotation=45)

#  Top Skills Distribution Across Top Tracks (Stacked Bar)
skill_track_counts_top.plot(kind='bar', stacked=True, ax=axes[1,1], colormap='tab20')
axes[1,1].set_title("Top Skills Distribution Across Top 5 Tracks", fontsize=16)
axes[1,1].set_xlabel("Track")
axes[1,1].set_ylabel("Count")
axes[1,1].tick_params(axis='x', rotation=45)
axes[1,1].legend(title='Skill', bbox_to_anchor=(1.05,1), loc='upper left')

plt.tight_layout(rect=[0,0,0.95,0.95])
plt.savefig("skills_dashboard.png", dpi=300)
plt.close()
print("Final polished dashboard saved as 'skills_dashboard.png'")

# Task 4.4: Save Business Insights
business_insights = """
Business Insights and Explanations:

Our analysis reveals that certain sectors, particularly those with lower average proficiency levels,
are facing significant skill gaps. Sectors lagging in digital competencies such as Data Analytics
and Programming and Coding may struggle to adopt new technologies, reducing competitiveness.

Why Upgrade Skills?
- Digital and analytical skills are critical for innovation and efficiency.
- Low proficiency leads to higher costs, slower decision-making, and talent challenges.
- Skill upgrades improve productivity and future-readiness.

Recommendations for Skill Upgrades:
- Prioritize training in high-demand skills.
- Collaborate with educational institutions.
- Track progress using regular assessments.
"""

with open('business_insights.txt', 'w') as f:
    f.write(business_insights)
print("Business insights saved as 'business_insights.txt'")

# Task 4.5: Completed
print("All tasks completed successfully! Star schema, dashboard, and insights are ready.")

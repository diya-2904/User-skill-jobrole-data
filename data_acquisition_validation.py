import pandas as pd

# Task 1.1: Gather data from the provided CSV file using pandas read_csv
df = pd.read_csv('s_users_skill_jobrole.csv')
print("Data loaded successfully. Shape:", df.shape)

# Task 1.2: Perform data validation checks by identifying unique counts
unique_sector = df['sector'].nunique()
unique_track = df['track'].nunique()
unique_jobrole = df['jobrole'].nunique()
print(f"Unique sectors: {unique_sector}")
print(f"Unique tracks: {unique_track}")
print(f"Unique jobroles: {unique_jobrole}")

# Task 1.3: Check for missing values in proficiency_level and skill_code
missing_prof = df['proficiency_level'].isnull().sum()
missing_skill = df['skill_code'].isnull().sum()
total_records = len(df)
print(f"Missing proficiency_level: {missing_prof}")
print(f"Missing skill_code: {missing_skill}")

# Task 1.4: Standardize the schema
# Convert date columns to datetime
df['created_at'] = pd.to_datetime(df['created_at'], errors='coerce')
df['updated_at'] = pd.to_datetime(df['updated_at'], errors='coerce')
df['deleted_at'] = pd.to_datetime(df['deleted_at'], errors='coerce')
# proficiency_level can be string or numeric, keep as is
# Other columns are strings

# Task 1.5: Clean the data by removing rows with missing values in key columns
df_clean = df.dropna(subset=['proficiency_level', 'skill_code'])
print("After cleaning, shape:", df_clean.shape)

# Task 1.6: Generate metadata report
report = f"""
Metadata Report:

Total Records: {total_records}
Unique Sectors: {unique_sector}
Unique Tracks: {unique_track}
Unique Jobroles: {unique_jobrole}
Missing Proficiency Level: {missing_prof} ({missing_prof/total_records*100:.2f}%)
Missing Skill Code: {missing_skill} ({missing_skill/total_records*100:.2f}%)

After Cleaning: {len(df_clean)} records
"""
print(report)

# Save report to file
with open('metadata_report.txt', 'w') as f:
    f.write(report)

# Task 1.7: Save the cleaned dataset to a new CSV file
df_clean.to_csv('cleaned_s_users_skill_jobrole.csv', index=False)
print("Cleaned CSV saved as 'cleaned_s_users_skill_jobrole.csv'")
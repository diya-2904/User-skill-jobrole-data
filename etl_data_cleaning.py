import pandas as pd

# Extract: Load the cleaned data from Sprint 1
print("Extract: Loading cleaned data from Sprint 1")
df = pd.read_csv('cleaned_s_users_skill_jobrole.csv')
print(f"Loaded {len(df)} records from cleaned_s_users_skill_jobrole.csv")

# Transform 1: Remove duplicated entries based on jobrole, skill, proficiency_level
print("Transform 1: Removing duplicates based on jobrole, skill, proficiency_level")
initial_count = len(df)
df = df.drop_duplicates(subset=['jobrole', 'skill', 'proficiency_level'])
print(f"Removed {initial_count - len(df)} duplicate records")

# Transform 2: Remove outdated or irrelevant information (rows where deleted_at is not null)
print("Transform 2: Removing rows where deleted_at is not null")
initial_count = len(df)
df = df[df['deleted_at'].isnull()]
print(f"Removed {initial_count - len(df)} outdated records")

# Transform 3: Standardize proficiency_level to uniform integer format (Levels 1-6)
print("Transform 3: Standardizing proficiency_level to integers 1-6")
def map_proficiency_level(level):
    if isinstance(level, str):
        mapping = {
            'Beginner': 1,
            'Intermediate': 3,
            'Advanced': 5,
            'Expert': 6
        }
        return mapping.get(level, pd.to_numeric(level, errors='coerce'))  # if not mapped, try to convert to number
    else:
        return int(level) if pd.notna(level) else level

df['proficiency_level'] = df['proficiency_level'].apply(map_proficiency_level)
df['proficiency_level'] = df['proficiency_level'].astype('Int64')  # nullable int
print("Proficiency levels standardized")

# Load: Save the pre-processed feature set
print("Load: Saving pre-processed feature set")
df.to_csv('preprocessed_feature_set.csv', index=False)
print(f"Saved {len(df)} records to preprocessed_feature_set.csv")

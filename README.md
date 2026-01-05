# User-skill-jobrole-data

## Project Overview
This project analyzes user skills across different job roles, tracks, and sectors. The workflow includes **data ingestion, cleaning, transformation, exploratory data analysis (EDA), visualization, and business insights**. The final deliverable is a polished dashboard and supporting artifacts, highlighting **skill gaps and proficiency trends**.

**Technologies Used:**  
- Python (pandas, matplotlib, seaborn, scikit-learn)  
- CSV data files  
- Data visualization for business insights  

---

## Sprint 1: Data Ingestion & Baseline Cleaning
**Objective:** Create a clean, reliable baseline dataset.  

**Steps:**
1. **Data Loading**  
   - Imported the raw dataset using `pandas.read_csv`.  
   - Verified successful loading by checking dataset shape.

2. **Data Validation**  
   - Checked unique counts for **sectors, tracks, and job roles**.  

3. **Missing Value Analysis**  
   - Identified missing values in `proficiency_level` and `skill_code`.  
   - Calculated missing record counts and percentages.

4. **Schema Standardization**  
   - Converted date columns (`created_at`, `updated_at`, `deleted_at`) to datetime format.  

5. **Data Cleaning**  
   - Removed rows with missing critical values.  
   - Saved cleaned dataset as `cleaned_s_users_skill_jobrole.csv`.

6. **Metadata Report Generation**  
   - Generated metadata report including total records, unique counts, missing values, and post-cleaning statistics.  
   - Saved as `metadata_report.txt`.

---

## Sprint 2: ETL (Extract, Transform, Load)
**Objective:** Transform the cleaned dataset into a pre-processed feature set.  

**Steps:**
1. **Extract**  
   - Loaded `cleaned_s_users_skill_jobrole.csv`.

2. **Transform – Duplicate Removal**  
   - Removed duplicates based on `jobrole`, `skill`, and `proficiency_level`.

3. **Transform – Remove Outdated Records**  
   - Filtered rows where `deleted_at` was not null.

4. **Transform – Proficiency Standardization**  
   - Converted `proficiency_level` into uniform integers (1–6).  

5. **Load**  
   - Saved the preprocessed dataset as `preprocessed_feature_set.csv`.

---

## Sprint 3: Exploratory Data Analysis & Correlation
**Objective:** Explore skill distributions and trends.  

**Steps:**
1. **Skill Frequency Analysis**  
   - Analyzed frequency of key skills across tracks.

2. **Proficiency Trend Analysis**  
   - Calculated average proficiency by sector.

3. **Encoding Categorical Data**  
   - Applied **Label Encoding** to `sector` and `track`.

4. **Correlation Analysis**  
   - Computed correlations:  
     - Sector vs Proficiency  
     - Track vs Proficiency  
   - Visualized results using heatmaps (`sector_proficiency_heatmap.png`, `track_proficiency_heatmap.png`).

---

## Sprint 4: Data Modeling, Visualization & Insights
**Objective:** Build dashboard, model data, and derive business insights.  

**Steps:**
1. **Star Schema Design**  
   - Created dimensional model:  
     - Fact Table: `Skills_Fact`  
     - Dimension Tables: `Jobrole_Dim`, `Sector_Dim`, `Skill_Dim`, `Track_Dim`  
   - Saved schema as `star_schema_design.txt`.

2. **Data Preparation for Dashboard**  
   - Identified **top 10 skills**, average proficiency by sector and track, and skill distribution across top tracks.

3. **Dashboard Creation**  
   - Built a 4-panel dashboard:  
     - Top skills (bar chart)  
     - Average proficiency by sector (horizontal bar)  
     - Average proficiency by track (line chart)  
     - Top skills distribution across top 5 tracks (stacked bar)  
   - Saved as `skills_dashboard.png`.

4. **Business Insights Documentation**  
   - Highlighted skill gaps and digital readiness.  
   - Recommended skill upgrades and training priorities.  
   - Saved insights as `business_insights.txt`.

5. **Project Completion**  
   - Verified execution of all tasks.  

---

## How to Run
1. Install dependencies:
pip install pandas matplotlib seaborn scikit-learn
2. Run scripts in order: 
- python data_acquisition_validation.py
- python etl_data_cleaning.py
- python analytics_insights.py
- python data_visualization.py








"""
Consolidated data cleaning script for all datasets
Processes raw data files and generates cleaned CSV outputs
"""

import pandas as pd
import os

# Define target IITs
target_iits = [
    "Indian Institute of Technology Bombay",
    "Indian Institute of Technology Delhi",
    "Indian Institute of Technology Madras",
    "Indian Institute of Technology Kanpur",
    "Indian Institute of Technology Kharagpur",
    "Indian Institute of Technology Roorkee",
    "Indian Institute of Technology Guwahati",
    "Indian Institute of Technology Jodhpur"
]

# Mapping for Excel college names to full IIT names
college_name_mapping = {
    "IIT Bombay": "Indian Institute of Technology Bombay",
    "IIT Delhi": "Indian Institute of Technology Delhi",
    "IIT Madras": "Indian Institute of Technology Madras",
    "IIT Kanpur": "Indian Institute of Technology Kanpur",
    "IIT Kharagpur": "Indian Institute of Technology Kharagpur",
    "IIT Roorkee": "Indian Institute of Technology Roorkee",
    "IIT Guwahati": "Indian Institute of Technology Guwahati",
    "IIT Jodhpur": "Indian Institute of Technology Jodhpur"
}

# Create dataset directory if it doesn't exist
os.makedirs('dataset', exist_ok=True)

print("=" * 60)
print("STARTING DATA CLEANING PROCESS")
print("=" * 60)

# ============================================================================
# 1. CLEAN JOSAA RANKS DATA
# ============================================================================
print("\n[1/3] Processing JOSAA Ranks data...")
print("      Loading raw_josaa.csv")

df_josaa = pd.read_csv('dataset/raw_josaa.csv')
df_josaa_filtered = df_josaa[df_josaa['Institute'].isin(target_iits)].copy()

df_josaa_cleaned = df_josaa_filtered.rename(columns={
    'Institute': 'college_name',
    'Academic_Program_Name': 'branch',
    'Seat_Type': 'category',
    'Gender': 'gender',
    'Opening_Rank': 'opening_rank',
    'Closing_Rank': 'closing_rank',
    'Year': 'year'
})

# Add round column
df_josaa_cleaned['round'] = 6

# Add quota column (assuming 'Seat_Type' relates to quota, adjust if needed)
# If there's a separate quota column in raw data, update this mapping
df_josaa_cleaned['Quota'] = df_josaa_cleaned['category']

# Ensure correct column order
josaa_columns = ['college_name', 'Quota', 'gender', 'year', 'branch', 
                 'closing_rank', 'opening_rank', 'category', 'round']
df_josaa_final = df_josaa_cleaned[josaa_columns]

# Remove duplicates if any
df_josaa_final = df_josaa_final.drop_duplicates()

print(f"      Rows processed: {len(df_josaa_final)}")
print("      Saving to dataset/josaa_ranks.csv")
df_josaa_final.to_csv('dataset/josaa_ranks.csv', index=False)

# ============================================================================
# 2. CLEAN SEAT MATRIX DATA
# ============================================================================
print("\n[2/3] Processing Seat Matrix data...")
print("      Loading raw_seat_matrix.csv")

df_seats = pd.read_csv('dataset/raw_seat_matrix.csv')

# Fix double spaces in institute names
df_seats['Institute Name'] = df_seats['Institute Name'].str.replace(r'\s+', ' ', regex=True)

df_seats_filtered = df_seats[df_seats['Institute Name'].isin(target_iits)].copy()

categories = ['OPEN', 'OPEN-PwD', 'GEN-EWS', 'GEN-EWS-PwD', 'SC', 'SC-PwD', 
              'ST', 'ST-PwD', 'OBC-NCL', 'OBC-NCL-PwD']

df_seats_melted = pd.melt(
    df_seats_filtered,
    id_vars=['Institute Name', 'Program Name', 'Seat Pool'],
    value_vars=categories,
    var_name='category',
    value_name='number_of_seats'
)

df_seats_cleaned = df_seats_melted.rename(columns={
    'Institute Name': 'college_name',
    'Program Name': 'branch',
    'Seat Pool': 'gender'
})

# Add year column
df_seats_cleaned['year'] = 2024

# Filter out rows with 0 or negative seats
df_seats_clean = df_seats_cleaned[df_seats_cleaned['number_of_seats'] > 0].copy()

# Ensure correct column order
seats_columns = ['college_name', 'branch', 'gender', 'category', 'number_of_seats', 'year']
df_seats_final = df_seats_clean[seats_columns]

# Remove duplicates if any
df_seats_final = df_seats_final.drop_duplicates()

print(f"      Rows processed: {len(df_seats_final)}")
print("      Saving to dataset/seat_matrix.csv")
df_seats_final.to_csv('dataset/seat_matrix.csv', index=False)

# ============================================================================
# 3. CLEAN FEES & PLACEMENTS DATA
# ============================================================================
print("\n[3/3] Processing Fees & Placements data...")
print("      Loading ENGINEERING COLLEGE.xlsx")

df_fees = pd.read_excel('dataset/ENGINEERING COLLEGE.xlsx', sheet_name='Sheet1')

# Map college names to full IIT names
df_fees['college_name'] = df_fees['College'].map(college_name_mapping)

# Filter for only target IITs (keep only those with valid college_name mapping)
df_fees_filtered = df_fees[df_fees['college_name'].notna()].copy()
df_fees_filtered = df_fees_filtered[df_fees_filtered['college_name'].isin(target_iits)].copy()

if len(df_fees_filtered) > 0:
    # Extract fee information
    df_fees_base = df_fees_filtered[['college_name', 'Fees', 'Quality of Food']].copy()
    df_fees_base = df_fees_base.rename(columns={
        'Fees': 'fee_4_years_lakhs',
        'Quality of Food': 'food_rating'
    })

    # Clean fee values - remove rupee symbols, "Lakh" text, and convert to numeric
    # Format: "₹8.00 Lakh" -> 8.00
    df_fees_base['fee_4_years_lakhs'] = df_fees_base['fee_4_years_lakhs'].astype(str)
    df_fees_base['fee_4_years_lakhs'] = df_fees_base['fee_4_years_lakhs'].str.replace('₹', '', regex=False)
    df_fees_base['fee_4_years_lakhs'] = df_fees_base['fee_4_years_lakhs'].str.replace('Lakh', '', regex=False)
    df_fees_base['fee_4_years_lakhs'] = df_fees_base['fee_4_years_lakhs'].str.strip()
    
    df_fees_base['fee_4_years_lakhs'] = pd.to_numeric(
        df_fees_base['fee_4_years_lakhs'], 
        errors='coerce'
    )

    # Remove rows with missing fee data
    df_fees_base = df_fees_base.dropna(subset=['fee_4_years_lakhs']).copy()

    # Get unique branches from seat_matrix for each college
    unique_branches = df_seats_final[['college_name', 'branch']].drop_duplicates()

    # Merge fees data with all branches
    df_fees_clean = df_fees_base.merge(unique_branches, on='college_name', how='left')

    # Ensure correct column order
    fees_columns = ['college_name', 'branch', 'fee_4_years_lakhs', 'food_rating']
    df_fees_final = df_fees_clean[fees_columns]

    # Remove rows where branch is NaN
    df_fees_final = df_fees_final.dropna(subset=['branch']).copy()

    # Remove duplicates if any
    df_fees_final = df_fees_final.drop_duplicates()
else:
    # If no fees data available, create empty dataframe with correct columns
    fees_columns = ['college_name', 'branch', 'fee_4_years_lakhs', 'food_rating']
    df_fees_final = pd.DataFrame(columns=fees_columns)

print(f"      Rows processed: {len(df_fees_final)}")
print("      Saving to dataset/fees_placements.csv")
df_fees_final.to_csv('dataset/fees_placements.csv', index=False)

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 60)
print(f"\n✓ josaa_ranks.csv: {len(df_josaa_final)} rows")
print(f"  Columns: {', '.join(josaa_columns)}")

print(f"\n✓ seat_matrix.csv: {len(df_seats_final)} rows")
print(f"  Columns: {', '.join(seats_columns)}")

print(f"\n✓ fees_placements.csv: {len(df_fees_final)} rows")
print(f"  Columns: {', '.join(fees_columns)}")

print("\n" + "=" * 60)
print("All cleaned files are ready for database ingestion!")
print("=" * 60)

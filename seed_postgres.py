import pandas as pd
from models import SessionLocal, engine
from databases import Base, finding_colleges, seat_matrix, college_stats
import os

print("Connecting to Cloud Database and creating tables...")
# This will now create tables on your Neon/Supabase cloud DB
Base.metadata.create_all(bind=engine)

def safe_int(value):
    try:
        return int(float(value))
    except (ValueError, TypeError):
        return 0

def seed_database():
    db = SessionLocal()
    
    try:
        # --- 1. JOSAA RANKS ---
        print("\n[1/3] Ingesting JoSAA Ranks...")
        ranks_df = pd.read_csv('dataset/josaa_ranks.csv') 
        for _, row in ranks_df.iterrows():
            record = finding_colleges(
                college_name=row['college_name'],
                branch=row['branch'],
                # Using 'category' as defined in your cleaning script
                category=row['category'], 
                gender=row['gender'],
                opening_rank=safe_int(row['opening_rank']),
                closing_rank=safe_int(row['closing_rank']),
                round=row.get('round', 6), 
                year_data=row['year'],
                nirf=row.get('nirf', 0)
            )
            db.add(record)
        db.commit() # Save JoSAA data immediately
        print("✓ JoSAA Ranks saved to cloud!")

        # --- 2. SEAT MATRIX ---
        print("\n[2/3] Ingesting Seat Matrix...")
        seats_df = pd.read_csv('dataset/seat_matrix.csv')
        for _, row in seats_df.iterrows():
            seat_record = seat_matrix(
                college_name=row['college_name'],
                branch=row['branch'],
                category=row['category'],
                gender=row['gender'],
                year_data=row['year'],
                number_of_seats=safe_int(row['number_of_seats'])
            )
            db.add(seat_record)
        db.commit() # Save Seat Matrix immediately
        print("✓ Seat Matrix saved to cloud!")

        # --- 3. COLLEGE STATS ---
        print("\n[3/3] Ingesting College Stats (Fees/Placements/Food)...")
        stats_df = pd.read_csv('dataset/fees_placements.csv')
        for _, row in stats_df.iterrows():
            stat_record = college_stats(
                college_name=row['college_name'],
                branch=row['branch'],
                # Handle potential NaNs in fees
                fee_4_years_lakhs=float(row['fee_4_years_lakhs']) if pd.notna(row['fee_4_years_lakhs']) else 0.0,
                # Assuming median_placement isn't in this specific CSV yet based on your cleaning script, defaulting to 0
                median_placement_lakhs=0.0, 
                highest_placement_lakhs=0.0,
                food_rating=str(row.get('food_rating', 'N/A'))
            )
            db.add(stat_record)
        db.commit() # Save College Stats immediately
        print("✓ College Stats saved to cloud!")
        
        
        print("SUCCESS! All datasets are live on the Cloud Database.")
        
    except Exception as e:
        db.rollback()
        print(f"\n ERROR during ingestion: {e}")
        print("Check your CSV headers or data types.")
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
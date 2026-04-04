import os
import psycopg2
from dotenv import load_dotenv


load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

full_question_bank = [
    ("Is talkative", "big_five", [0,0,1,0,0, 0,0,0,1,0,0]),
    ("Tends to find fault with others", "big_five", [0,0,0,1,0, 0,0,0,0,0,0]),
    ("Does a thorough job", "big_five", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Is depressed, blue", "big_five", [0,0,0,0,1, 0,0,0,0,0,0]),
    ("Is original, comes up with new ideas", "big_five", [1,0,0,0,0, 0,0,1,0,0,0]),
    ("Is reserved", "big_five", [0,0,1,0,0, 0,0,0,0,0,0]),
    ("Is helpful and unselfish with others", "big_five", [0,0,0,1,0, 0,0,0,1,0,0]),
    ("Can be somewhat careless", "big_five", [0,1,0,0,0, 0,0,0,0,0,0]),
    ("Is relaxed, handles stress well", "big_five", [0,0,0,0,1, 0,0,0,0,0,0]),
    ("Is curious about many different things", "big_five", [1,0,0,0,0, 0,1,0,0,0,0]),
    ("Is full of energy", "big_five", [0,0,1,0,0, 0,0,0,0,0,0]),
    ("Starts quarrels with others", "big_five", [0,0,0,1,0, 0,0,0,0,0,0]),
    ("Is a reliable worker", "big_five", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Can be tense", "big_five", [0,0,0,0,1, 0,0,0,0,0,0]),
    ("Is ingenious, a deep thinker", "big_five", [1,0,0,0,0, 0,1,0,0,0,0]),
    ("Generates a lot of enthusiasm", "big_five", [0,0,1,0,0, 0,0,0,0,1,0]),
    ("Has a forgiving nature", "big_five", [0,0,0,1,0, 0,0,0,0,0,0]),
    ("Tends to be disorganized", "big_five", [0,1,0,0,0, 0,0,0,0,0,0]),
    ("Worries a lot", "big_five", [0,0,0,0,1, 0,0,0,0,0,0]),
    ("Has an active imagination", "big_five", [1,0,0,0,0, 0,0,1,0,0,0]),
    ("Tends to be quiet", "big_five", [0,0,1,0,0, 0,0,0,0,0,0]),
    ("Is generally trusting", "big_five", [0,0,0,1,0, 0,0,0,0,0,0]),
    ("Tends to be lazy", "big_five", [0,1,0,0,0, 0,0,0,0,0,0]),
    ("Is emotionally stable, not easily upset", "big_five", [0,0,0,0,1, 0,0,0,0,0,0]),
    ("Is inventive", "big_five", [1,0,0,0,0, 0,1,0,0,0,0]),
    ("Has an assertive personality", "big_five", [0,0,1,0,0, 0,0,0,0,1,0]),
    ("Can be cold and aloof", "big_five", [0,0,0,1,0, 0,0,0,0,0,0]),
    ("Perseveres until the task is finished", "big_five", [0,1,0,0,0, 1,0,0,0,0,0]),
    ("Can be moody", "big_five", [0,0,0,0,1, 0,0,0,0,0,0]),
    ("Values artistic, aesthetic experiences", "big_five", [1,0,0,0,0, 0,0,1,0,0,0]),
    ("Is sometimes shy, inhibited", "big_five", [0,0,1,0,0, 0,0,0,0,0,0]),
    ("Is considerate and kind to almost everyone", "big_five", [0,0,0,1,0, 0,0,0,1,0,0]),
    ("Does things efficiently", "big_five", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Remains calm in tense situations", "big_five", [0,0,0,0,1, 0,0,0,0,0,0]),
    ("Prefers work that is routine", "big_five", [1,0,0,0,0, 0,0,0,0,0,1]),
    ("Is outgoing, sociable", "big_five", [0,0,1,0,0, 0,0,0,1,1,0]),
    ("Is sometimes rude to others", "big_five", [0,0,0,1,0, 0,0,0,0,0,0]),
    ("Makes plans and follows through with them", "big_five", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Gets nervous easily", "big_five", [0,0,0,0,1, 0,0,0,0,0,0]),
    ("Likes to reflect, play with ideas", "big_five", [1,0,0,0,0, 0,1,0,0,0,0]),
    ("Has few artistic interests", "big_five", [1,0,0,0,0, 0,0,1,0,0,0]),
    ("Likes to cooperate with others", "big_five", [0,0,0,1,0, 0,0,0,1,0,0]),
    ("Is easily distracted", "big_five", [0,1,0,0,0, 0,0,0,0,0,0]),
    ("Is sophisticated in art, music, or literature", "big_five", [1,0,0,0,0, 0,0,1,0,0,0]),


    ("Build kitchen cabinets", "onet", [0,1,0,0,0, 1,0,0,0,0,0]),
    ("Lay brick or tile", "onet", [0,1,0,0,0, 1,0,0,0,0,0]),
    ("Repair household appliances", "onet", [0,0,0,0,0, 1,0,0,0,0,0]),
    ("Raise fish in a fish hatchery", "onet", [0,0,0,0,0, 1,0,0,0,0,0]),
    ("Assemble electronic parts", "onet", [0,1,0,0,0, 1,0,0,0,0,0]),
    ("Drive a truck to deliver packages", "onet", [0,1,0,0,0, 1,0,0,0,0,0]),
    ("Test the quality of parts before shipment", "onet", [0,1,0,0,0, 1,0,0,0,0,0]),
    ("Repair and install locks", "onet", [0,1,0,0,0, 1,0,0,0,0,0]),
    ("Set up and operate machines to make products", "onet", [0,1,0,0,0, 1,0,0,0,0,0]),
    ("Put out forest fires", "onet", [0,1,0,0,0, 1,0,0,0,0,0]),
    ("Develop a new medicine", "onet", [1,0,0,0,0, 0,1,0,0,0,0]),
    ("Study ways to reduce water pollution", "onet", [1,0,0,0,0, 0,1,0,0,0,0]),
    ("Conduct chemical experiments", "onet", [0,1,0,0,0, 0,1,0,0,0,0]),
    ("Study the movement of planets", "onet", [1,0,0,0,0, 0,1,0,0,0,0]),
    ("Examine blood samples using a microscope", "onet", [0,1,0,0,0, 0,1,0,0,0,0]),
    ("Investigate the cause of a fire", "onet", [0,0,0,0,0, 0,1,0,0,0,0]),
    ("Develop a way to better predict the weather", "onet", [1,0,0,0,0, 0,1,0,0,0,0]),
    ("Work in a biology lab", "onet", [0,1,0,0,0, 0,1,0,0,0,0]),
    ("Invent a replacement for sugar", "onet", [1,0,0,0,0, 0,1,0,0,0,0]),
    ("Do laboratory tests to identify diseases", "onet", [0,1,0,0,0, 0,1,0,0,0,0]),
    ("Write books or plays", "onet", [1,0,0,0,0, 0,0,1,0,0,0]),
    ("Play a musical instrument", "onet", [0,0,0,0,0, 0,0,1,0,0,0]),
    ("Compose or arrange music", "onet", [1,0,0,0,0, 0,0,1,0,0,0]),
    ("Draw pictures", "onet", [0,0,0,0,0, 0,0,1,0,0,0]),
    ("Create special effects for movies", "onet", [1,0,0,0,0, 0,0,1,0,0,0]),
    ("Paint sets for plays", "onet", [0,0,0,0,0, 0,0,1,0,0,0]),
    ("Write scripts for movies or TV", "onet", [1,0,0,0,0, 0,0,1,0,0,0]),
    ("Perform jazz or tap dance", "onet", [0,0,1,0,0, 0,0,1,0,0,0]),
    ("Sing in a band", "onet", [0,0,1,0,0, 0,0,1,0,0,0]),
    ("Edit movies", "onet", [0,1,0,0,0, 0,0,1,0,0,0]),
    ("Teach an individual an exercise routine", "onet", [0,0,1,1,0, 0,0,0,1,0,0]),
    ("Help people with personal problems", "onet", [0,0,0,1,0, 0,0,0,1,0,0]),
    ("Give career guidance to people", "onet", [0,0,1,1,0, 0,0,0,1,0,0]),
    ("Perform rehabilitation therapy", "onet", [0,0,0,1,0, 0,0,0,1,0,0]),
    ("Volunteer at a non-profit organization", "onet", [0,0,1,1,0, 0,0,0,1,0,0]),
    ("Teach children how to play sports", "onet", [0,0,1,1,0, 0,0,0,1,0,0]),
    ("Teach sign language to people", "onet", [0,0,0,1,0, 0,0,0,1,0,0]),
    ("Help conduct group therapy", "onet", [0,0,1,1,0, 0,0,0,1,0,0]),
    ("Take care of children at a day-care", "onet", [0,0,0,1,0, 0,0,0,1,0,0]),
    ("Teach a high-school class", "onet", [0,0,1,1,0, 0,0,0,1,0,0]),
    ("Buy and sell stocks and bonds", "onet", [0,1,0,0,0, 0,0,0,0,1,0]),
    ("Manage a retail store", "onet", [0,1,1,0,0, 0,0,0,0,1,0]),
    ("Operate a beauty salon", "onet", [0,1,1,0,0, 0,0,0,0,1,0]),
    ("Manage a department within a company", "onet", [0,1,1,0,0, 0,0,0,0,1,0]),
    ("Start your own business", "onet", [1,0,1,0,0, 0,0,0,0,1,0]),
    ("Negotiate business contracts", "onet", [0,0,1,1,0, 0,0,0,0,1,0]),
    ("Represent a client in a lawsuit", "onet", [0,1,1,0,0, 0,0,0,0,1,0]),
    ("Market a new line of clothing", "onet", [1,0,1,0,0, 0,0,0,0,1,0]),
    ("Sell merchandise at department store", "onet", [0,0,1,1,0, 0,0,0,0,1,0]),
    ("Manage a clothing store", "onet", [0,1,1,0,0, 0,0,0,0,1,0]),
    ("Develop spreadsheet using software", "onet", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Proofread records or forms", "onet", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Load software into large network", "onet", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Operate a calculator", "onet", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Keep shipping and receiving records", "onet", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Calculate the wages of employees", "onet", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Inventory supplies using computer", "onet", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Record rent payments", "onet", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Keep inventory records", "onet", [0,1,0,0,0, 0,0,0,0,0,1]),
    ("Stamp, sort, and distribute mail", "onet", [0,1,0,0,0, 0,0,0,0,0,1])
]

def run_ingestion():
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()
        print("Connected to PostgreSQL. Starting ingestion...")
        
        cur.execute("TRUNCATE TABLE assessment_questions;")
        
        query = "INSERT INTO assessment_questions (question_text, source, q_vector) VALUES (%s, %s, %s)"
        cur.executemany(query, full_question_bank)
        
        conn.commit()
        print(f"Success! {len(full_question_bank)} questions ingested into Counsel.ai.")
        
    except Exception as e:
        print(f"Error during ingestion: {e}")
    finally:
        if conn:
            cur.close()
            conn.close()

if __name__ == "__main__":
    run_ingestion()
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

def get_assessment_item_logic(question_id: int):
    """
    Core logic to fetch the question and 11-dim Q-vector.
    Indices: 0-4: OCEAN | 5-10: RIASEC
    """
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()
        
        
        cur.execute(
            "SELECT question_text, q_vector FROM assessment_questions WHERE id = %s", 
            (question_id,)
        )
        row = cur.fetchone()
        
        if row:
            return {
                "question": row[0],
                "q_vector": row[1] 
            }
        return {"error": f"Question ID {question_id} not found."}
    except Exception as e:
        return {"error": str(e)}
    finally:
        if 'conn' in locals():
            cur.close()
            conn.close()
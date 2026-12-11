import sqlite3

DB_PATH = "smartresume.db"


def create_table():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_name TEXT,
            match_score INTEGER,
            matched_skills TEXT,
            missing_skills TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(resume_name, score, matched, missing):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO analysis_history
        (resume_name, match_score, matched_skills, missing_skills)
        VALUES (?, ?, ?, ?)
    """, (resume_name, score, ", ".join(matched), ", ".join(missing)))

    connection.commit()
    connection.close()
def get_analysis_history():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM analysis_history
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    connection.close()

    return [
        {
            "id": row[0],
            "resume_name": row[1],
            "match_score": row[2],
            "matched_skills": row[3],
            "missing_skills": row[4]
        }
        for row in rows
    ]

create_table()
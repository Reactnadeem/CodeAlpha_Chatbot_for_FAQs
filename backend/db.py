import sqlite3

conn = sqlite3.connect("chatbot.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS chats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    answer TEXT
)
""")

conn.commit()


def save_chat(question, answer):
    cursor.execute(
        "INSERT INTO chats (question, answer) VALUES (?,?)", (question, answer)
    )
    conn.commit()

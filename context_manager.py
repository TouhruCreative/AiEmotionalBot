import sqlite3
import os

# Путь к базе. В докере это будет /app/data/history.db
DB_PATH = os.path.join("data", "history.db")

def init_db():
    """Создает базу и таблицу, если их еще нет"""
    # Создаем папку data, если её нет (на всякий случай)
    os.makedirs("data", exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    # Создаем таблицу. Если она уже есть, команда просто пропустится.
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS context (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            sender TEXT,
            text TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_to_context(user_id, sender, text):
    init_db() # Гарантируем, что таблица существует
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO context (user_id, sender, text) VALUES (?, ?, ?)", 
                   (str(user_id), sender, text))
    conn.commit()
    conn.close()

def read_context(user_id, limit=10):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    # Берем последние 10 сообщений
    cursor.execute('''
        SELECT sender, text FROM (
            SELECT sender, text, id FROM context 
            WHERE user_id = ? 
            ORDER BY id DESC LIMIT ?
        ) ORDER BY id ASC
    ''', (str(user_id), limit))
    rows = cursor.fetchall()
    conn.close()
    
    context_str = ""
    for sender, text in rows:
        context_str += f"{sender}\n{text}\n"
    return context_str

def clear_context(user_id):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM context WHERE user_id = ?", (str(user_id),))
    conn.commit()
    conn.close()
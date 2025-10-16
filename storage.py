import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), "bot_data.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS leads (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    phone TEXT,
                    source TEXT,
                    note TEXT,
                    created_at TEXT
                )''')
    c.execute('''CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sender TEXT,
                    text TEXT,
                    intent TEXT,
                    created_at TEXT
                )''')
    conn.commit()
    conn.close()

def save_lead(lead: dict):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO leads (phone, source, note, created_at) VALUES (?, ?, ?, ?)", (
        lead.get("phone"),
        lead.get("from") or lead.get("source"),
        lead.get("note"),
        lead.get("created_at")
    ))
    conn.commit()
    conn.close()

def save_message(sender, text, intent, created_at):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO messages (sender, text, intent, created_at) VALUES (?, ?, ?, ?)", (
        sender, text, intent, created_at
    ))
    conn.commit()
    conn.close()

def get_all_leads():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT id, phone, source, note, created_at FROM leads ORDER BY id DESC")
    rows = c.fetchall()
    conn.close()
    leads = [{"id": r[0], "phone": r[1], "source": r[2], "note": r[3], "created_at": r[4]} for r in rows]
    return leads

def clear_leads():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM leads")
    conn.commit()
    conn.close()

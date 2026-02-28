import sqlite3

def create_table():
    conn = sqlite3.connect("cloud.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS server_metrics (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        server_id INTEGER,
        cpu INTEGER,
        memory INTEGER,
        network INTEGER,
        state TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_metrics(server_id, cpu, memory, network, state):
    conn = sqlite3.connect("cloud.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO server_metrics (server_id, cpu, memory, network, state)
    VALUES (?, ?, ?, ?, ?)
    """, (server_id, cpu, memory, network, state))

    conn.commit()
    conn.close()


# Créer table automatiquement
create_table()
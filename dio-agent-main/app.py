import sqlite3

def get_connection():
    # Banco em memória apenas para simulação de laboratório
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT)")
    return conn

def login(username: str, password: str):
    conn = get_connection()
    try:
        # Parâmetros mantêm as entradas como dados, não como parte do SQL.
        cursor = conn.execute(
            "SELECT id, username, role FROM users WHERE username = ? AND password = ?",
            (username, password),
        )
        user = cursor.fetchone()
    finally:
        conn.close()

    if user:
        return {"authenticated": True, "user": user}
    return {"authenticated": False}

if __name__ == "__main__":
    print(login("admin", "123"))

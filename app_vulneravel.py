import sqlite3

def get_connection():
    # Banco em memória apenas para simulação de laboratório
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT)")
    return conn

def login(username: str, password: str):
    conn = get_connection()
    cursor = conn.cursor()

    # VULNERABILIDADE INTENCIONAL (laboratório): concatenação direta de entrada do usuário
    query = f"SELECT id, username, role FROM users WHERE username = '{username}' AND password = '{password}'"
    
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()

    if user:
        return {"authenticated": True, "user": user}
    return {"authenticated": False}

if __name__ == "__main__":
    print(login("admin", "123"))

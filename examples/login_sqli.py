import sqlite3


def setup_db():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    cursor.execute(
        "INSERT INTO users (username, password) VALUES ('admin', 'super_secret_123')"
    )
    conn.commit()
    return conn


def login_vulnerable(conn, username: str, password: str) -> bool:
    """Exemplo VULNERÁVEL a SQL Injection por concatenação direta."""
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    return cursor.fetchone() is not None


def login_secure(conn, username: str, password: str) -> bool:
    """Exemplo SEGURO usando consulta parametrizada."""
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password),
    )
    return cursor.fetchone() is not None


if __name__ == "__main__":
    db = setup_db()

    # Teste de ataque SQL Injection: bypass de autenticação sem saber a senha
    payload = "admin' --"
    print("Login vulnerável com payload:", login_vulnerable(db, payload, "qualquer_coisa"))
    print("Login seguro com payload:    ", login_secure(db, payload, "qualquer_coisa"))

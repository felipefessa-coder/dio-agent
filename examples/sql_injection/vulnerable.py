
import sqlite3

def create_database():
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT
        )
    """)

    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("admin", "admin123")
    )

    connection.commit()
    return connection


def login(connection, username, password):
    query = (
        "SELECT * FROM users "
        f"WHERE username = '{username}' "
        f"AND password = '{password}'"
    )

    print("Consulta executada:", query)

    cursor = connection.cursor()
    cursor.execute(query)

    return cursor.fetchone() is not None


if __name__ == "__main__":
    connection = create_database()

    username = input("Usuário: ")
    password = input("Senha: ")

    if login(connection, username, password):
        print("Login realizado com sucesso!")
    else:
        print("Usuário ou senha inválidos.")

    connection.close()

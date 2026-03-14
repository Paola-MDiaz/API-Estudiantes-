import sqlite3

def get_db_connection():
    conn = sqlite3.connect('universidad.db')
    conn.row_factory = sqlite3.Row # Esto permite acceder a las columnas por nombre
    return conn

def crear_tabla():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            carrera TEXT NOT NULL,
            semestre INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
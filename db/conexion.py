import sqlite3

# 🔌 Conexión a SQLite
def conectar_db():
    conexion = sqlite3.connect("gestpay.db")
    return conexion


# 🧱 Crear tabla si no existe
def crear_tabla():
    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS gastos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT NOT NULL,
            descripcion TEXT NOT NULL,
            categoria TEXT NOT NULL,
            monto REAL NOT NULL
        )
    """)

    conexion.commit()
    conexion.close()
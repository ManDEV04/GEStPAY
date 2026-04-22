from db.conexion import conectar_db


def obtener_gastos():
    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, fecha, descripcion, categoria, monto
        FROM gastos
        ORDER BY id DESC
    """)

    datos = cursor.fetchall()
    conexion.close()
    return datos


def insertar_gasto(fecha, descripcion, categoria, monto):
    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO gastos (fecha, descripcion, categoria, monto)
        VALUES (?, ?, ?, ?)
    """, (fecha, descripcion, categoria, monto))

    conexion.commit()
    conexion.close()


def eliminar_gasto(id):
    conexion = conectar_db()
    cursor = conexion.cursor()

    # 🔥 CAMBIO AQUÍ
    cursor.execute("DELETE FROM gastos WHERE id = ?", (id,))
    
    conexion.commit()
    conexion.close()


def actualizar_gasto(id, fecha, descripcion, categoria, monto):
    conexion = conectar_db()
    cursor = conexion.cursor()

    # 🔥 CAMBIO AQUÍ
    cursor.execute("""
        UPDATE gastos
        SET fecha = ?, descripcion = ?, categoria = ?, monto = ?
        WHERE id = ?
    """, (fecha, descripcion, categoria, monto, id))

    conexion.commit()
    conexion.close()


def obtener_gastos_por_categoria():
    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT categoria, SUM(monto)
        FROM gastos
        GROUP BY categoria
    """)

    datos = cursor.fetchall()
    conexion.close()
    return datos
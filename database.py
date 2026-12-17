"""Capa de datos: creación, sembrado y consultas de la base de datos SQLite."""

import sqlite3
from pathlib import Path

# Ruta del archivo de base de datos (relativa al archivo database.py)
DB_PATH = Path(__file__).with_name("productos.db")

# Productos iniciales para sembrar la base de datos (id, nombre, precio_clp, cantidad)
# (id, nombre, precio_clp, cantidad)
PRODUCTOS_INICIALES = [
    (1, "Coca-Cola", 1000, 10),
    (2, "Sprite", 1000, 8),
    (3, "Fanta", 1000, 6),
    (4, "Agua mineral", 500, 12),
    (5, "Jugo de naranja", 800, 7),
    (6, "Té helado", 900, 5),
    (7, "Café", 700, 9),
    (8, "Cerveza", 1500, 6),
    (9, "Papas fritas", 2000, 4),
    (10, "Doritos", 2300, 5),
    (11, "Chocolate", 1300, 8),
    (12, "Galletas", 2400, 10),
    (13, "Snickers", 2600, 3),
    (14, "Monster", 1500, 4),
    (15, "Redbull", 1500, 6),
]


def conectar():
    """Abre la conexión con el archivo de base de datos del repo."""
    return sqlite3.connect(DB_PATH)


def inicializar(conn):
    """Crea la tabla y la siembra solo la primera vez (stock persistente)."""
    conn.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            precio INTEGER NOT NULL CHECK (precio >= 0),
            cantidad INTEGER NOT NULL CHECK (cantidad >= 0)
        )
    """)
    if conn.execute("SELECT COUNT(*) FROM productos").fetchone()[0] == 0:
        conn.executemany(
            "INSERT INTO productos (id, nombre, precio, cantidad) VALUES (?, ?, ?, ?)",
            PRODUCTOS_INICIALES,
        )
        conn.commit()


def listar_productos(conn):
    """Devuelve el catálogo completo ordenado por identificador."""
    return conn.execute(
        "SELECT id, nombre, precio, cantidad FROM productos ORDER BY id"
    ).fetchall()


def obtener_producto(conn, producto_id):
    """Devuelve un producto por su id, o None si no existe."""
    return conn.execute(
        "SELECT id, nombre, precio, cantidad FROM productos WHERE id = ?",
        (producto_id,),
    ).fetchone()


def descontar_stock(conn, carrito):
    """Descuenta del catálogo las cantidades compradas en una sola transacción."""
    with conn:
        for producto_id, cantidad in carrito.items():
            if cantidad <= 0:
                raise ValueError(f"Cantidad inválida para producto {producto_id}: {cantidad}")
            cursor = conn.execute(
                """
                UPDATE productos
                SET cantidad = cantidad - ?
                WHERE id = ? AND cantidad >= ?
                """,
                (cantidad, producto_id, cantidad),
            )
            if cursor.rowcount == 0:
                raise ValueError(
                    f"Stock insuficiente o producto inexistente (id={producto_id})."
                )
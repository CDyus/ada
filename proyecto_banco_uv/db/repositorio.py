"""Acceso a SQLite."""
import sqlite3

from db.crear_bd import RUTA_BD, crear_bd


def conectar():
    if not RUTA_BD.exists():
        crear_bd()
    con = sqlite3.connect(RUTA_BD)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def cargar_clientes(con):
    filas = con.execute("SELECT documento, nombre, apellidos, ciudad FROM clientes")
    return [dict(f) for f in filas]


def cuentas_de(con, documento):
    return con.execute("SELECT numero, tipo, saldo FROM cuentas "
                       "WHERE documento = ? ORDER BY numero", (documento,)).fetchall()


def agregar_cliente(con, cliente, tipo, saldo):
    """Guarda cliente y cuenta en una sola transacción."""
    with con:
        con.execute("INSERT INTO clientes VALUES (:documento, :nombre, :apellidos, :ciudad)",
                    cliente)
        agregar_cuenta(con, cliente["documento"], tipo, saldo)


def agregar_cuenta(con, documento, tipo, saldo):
    numero = con.execute("SELECT COALESCE(MAX(numero), 100000) + 1 FROM cuentas").fetchone()[0]
    con.execute("INSERT INTO cuentas VALUES (?, ?, ?, ?)", (numero, documento, tipo, saldo))
    con.commit()
    return numero


def eliminar_cliente(con, documento):
    with con:
        con.execute("DELETE FROM clientes WHERE documento = ?", (documento,))


def eliminar_cuenta(con, documento, numero):
    with con:
        cur = con.execute("DELETE FROM cuentas WHERE numero = ? AND documento = ?",
                          (numero, documento))
    return cur.rowcount == 1

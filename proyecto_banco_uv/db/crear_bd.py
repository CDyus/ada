"""Genera banco.db con el esquema y datos ficticios (semilla fija = reproducible)."""
import random
import sqlite3
from pathlib import Path

CARPETA = Path(__file__).parent
RUTA_BD = CARPETA / "banco.db"

NOMBRES = ["Ana", "Luis", "Camila", "Andrés", "Valentina", "Juan", "Sofía",
           "Mateo", "Laura", "Santiago", "Daniela", "Felipe", "Mariana", "Carlos"]
APELLIDOS = ["García", "Rodríguez", "Martínez", "López", "Gómez", "Díaz",
             "Torres", "Ramírez", "Vargas", "Castro", "Moreno", "Ortiz", "Rojas"]
CIUDADES = ["Cali", "Palmira", "Tuluá", "Buga", "Buenaventura", "Yumbo"]


def crear_bd(cantidad=60, semilla=2026):
    azar = random.Random(semilla)
    con = sqlite3.connect(RUTA_BD)
    con.executescript((CARPETA / "sql" / "esquema.sql").read_text(encoding="utf-8"))
    numero = 100001
    for documento in azar.sample(range(10_000_000, 1_200_000_000), cantidad):
        apellidos = f"{azar.choice(APELLIDOS)} {azar.choice(APELLIDOS)}"
        con.execute("INSERT INTO clientes VALUES (?, ?, ?, ?)",
                    (documento, azar.choice(NOMBRES), apellidos, azar.choice(CIUDADES)))
        for tipo in azar.sample(["AHORROS", "CORRIENTE"], azar.randint(1, 2)):
            con.execute("INSERT INTO cuentas VALUES (?, ?, ?, ?)",
                        (numero, documento, tipo, azar.randrange(50_000, 20_000_000, 1000)))
            numero += 1
    con.commit()
    con.close()


if __name__ == "__main__":
    crear_bd()
    print("Base creada en", RUTA_BD)

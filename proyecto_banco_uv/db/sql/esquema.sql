DROP TABLE IF EXISTS cuentas;
DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    documento INTEGER PRIMARY KEY CHECK (documento > 0),
    nombre    TEXT NOT NULL,
    apellidos TEXT NOT NULL,
    ciudad    TEXT NOT NULL
);

CREATE TABLE cuentas (
    numero    INTEGER PRIMARY KEY,
    documento INTEGER NOT NULL REFERENCES clientes(documento) ON DELETE CASCADE,
    tipo      TEXT NOT NULL CHECK (tipo IN ('AHORROS', 'CORRIENTE')),
    saldo     REAL NOT NULL CHECK (saldo >= 0)
);

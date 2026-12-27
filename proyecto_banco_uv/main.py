"""Banco UV - menú principal."""
from pathlib import Path

import experimentos
from busquedas import busqueda_binaria, busqueda_lineal
from db import repositorio as repo
from db.crear_bd import crear_bd
from lista_doble import ListaDoble
from merge_sort import clave_nombre, exportar_csv, merge_sort

RUTA_CSV = Path(__file__).parent / "salida" / "clientes_ordenados.csv"

MENU = """
====== BANCO UV ======
 1. Recorrer adelante          7. Búsqueda lineal
 2. Recorrer atrás             8. Búsqueda binaria
 3. Consultar cliente          9. Ordenar (Merge Sort) y exportar CSV
 4. Agregar cliente           10. Comparar pasos vs n y log2(n)
 5. Agregar cuenta            11. Regenerar datos iniciales
 6. Eliminar cliente/cuenta    0. Salir"""


def pedir_entero(mensaje, minimo=0):
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= minimo:
                return valor
        except ValueError:
            pass
        print(f"Escriba un número entero mayor o igual a {minimo}.")


def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Este campo no puede quedar vacío.")


def pedir_tipo():
    while True:
        tipo = input("Tipo (AHORROS/CORRIENTE): ").strip().upper()
        if tipo in ("AHORROS", "CORRIENTE"):
            return tipo
        print("Tipo no válido.")


def confirmar(mensaje):
    while True:
        respuesta = input(f"{mensaje} (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"


def linea(c):
    return f"{c['documento']:>11}  {c['apellidos']}, {c['nombre']} ({c['ciudad']})"


def mostrar(con, cliente):
    print(linea(cliente))
    for cuenta in repo.cuentas_de(con, cliente["documento"]):
        print(f"      Cuenta {cuenta['numero']} {cuenta['tipo']:<9} ${cuenta['saldo']:,.0f}")


def pedir_nodo(lista):
    nodo = lista.buscar(pedir_entero("Documento: ", 1))
    if nodo is None:
        print("Cliente no encontrado.")
    return nodo


def agregar_cliente(con, lista):
    documento = pedir_entero("Documento: ", 1)
    if lista.buscar(documento):
        print("Ya existe un cliente con ese documento.")
        return
    cliente = {"documento": documento, "nombre": pedir_texto("Nombre: "),
               "apellidos": pedir_texto("Apellidos: "), "ciudad": pedir_texto("Ciudad: ")}
    tipo = pedir_tipo()
    repo.agregar_cliente(con, cliente, tipo, pedir_entero("Saldo inicial: "))
    lista.insertar(cliente)
    print("Cliente agregado.")


def eliminar(con, lista):
    nodo = pedir_nodo(lista)
    if nodo is None:
        return
    mostrar(con, nodo.cliente)
    documento = nodo.cliente["documento"]
    numero = pedir_entero("Número de cuenta a eliminar (0 = todo el cliente): ")
    objetivo = f"la cuenta {numero}" if numero else "el cliente y todas sus cuentas"
    if not confirmar(f"¿Eliminar {objetivo}?"):
        print("Operación cancelada. No se borró nada.")
    elif numero:
        ok = repo.eliminar_cuenta(con, documento, numero)
        print("Cuenta eliminada." if ok else "Esa cuenta no es de este cliente.")
    else:
        repo.eliminar_cliente(con, documento)
        lista.eliminar(nodo)
        print("Cliente eliminado.")


def main():
    con = repo.conectar()
    lista = ListaDoble(repo.cargar_clientes(con))
    while True:
        print(MENU)
        opcion = input("Opción: ").strip()
        if opcion == "0":
            break
        elif opcion in ("1", "2"):
            for cliente in (lista.adelante() if opcion == "1" else lista.atras()):
                print(linea(cliente))
            print("Total:", lista.tamano)
        elif opcion == "3":
            nodo = pedir_nodo(lista)
            if nodo:
                mostrar(con, nodo.cliente)
        elif opcion == "4":
            agregar_cliente(con, lista)
        elif opcion == "5":
            nodo = pedir_nodo(lista)
            if nodo:
                tipo = pedir_tipo()
                numero = repo.agregar_cuenta(con, nodo.cliente["documento"], tipo,
                                             pedir_entero("Saldo inicial: "))
                print("Cuenta creada:", numero)
        elif opcion == "6":
            eliminar(con, lista)
        elif opcion == "7":
            nodo, pasos = busqueda_lineal(lista, pedir_entero("Documento: ", 1))
            print(f"Pasos: {pasos} (n = {lista.tamano})")
            if nodo:
                mostrar(con, nodo.cliente)
            else:
                print("No encontrado.")
        elif opcion == "8":
            ordenados = merge_sort(list(lista.adelante()), clave=lambda c: c["documento"])
            documentos = [c["documento"] for c in ordenados]
            indice, pasos = busqueda_binaria(documentos, pedir_entero("Documento: ", 1))
            print(f"Pasos: {pasos} (n = {len(documentos)})")
            if indice >= 0:
                mostrar(con, ordenados[indice])
            else:
                print("No encontrado.")
        elif opcion == "9":
            ordenados = merge_sort(list(lista.adelante()), clave=clave_nombre)
            exportar_csv(ordenados, RUTA_CSV)
            for cliente in ordenados[:10]:
                print(linea(cliente))
            print(f"... {len(ordenados)} clientes exportados a {RUTA_CSV}")
        elif opcion == "10":
            experimentos.imprimir()
        elif opcion == "11":
            if confirmar("Se borrarán sus cambios. ¿Continuar?"):
                con.close()
                crear_bd()
                con = repo.conectar()
                lista = ListaDoble(repo.cargar_clientes(con))
                print("Datos regenerados.")
        else:
            print("Opción no válida.")
    con.close()


if __name__ == "__main__":
    main()

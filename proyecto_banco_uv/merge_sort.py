"""Merge Sort propio (divide y vencerás) y exportación a CSV."""
import csv


def merge_sort(datos, clave=lambda x: x, contador=None):
    """Retorna una lista nueva ordenada. contador[0] acumula comparaciones."""
    if len(datos) <= 1:
        return list(datos)
    medio = len(datos) // 2
    izq = merge_sort(datos[:medio], clave, contador)
    der = merge_sort(datos[medio:], clave, contador)
    return mezclar(izq, der, clave, contador)


def mezclar(izq, der, clave, contador):
    resultado = []
    i = j = 0
    while i < len(izq) and j < len(der):
        if contador is not None:
            contador[0] += 1
        if clave(izq[i]) <= clave(der[j]):  # <= mantiene la estabilidad
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado


def clave_nombre(cliente):
    tabla = str.maketrans("áéíóú", "aeiou")
    return (cliente["apellidos"].lower().translate(tabla),
            cliente["nombre"].lower().translate(tabla))


def exportar_csv(filas, ruta):
    ruta.parent.mkdir(exist_ok=True)
    # utf-8-sig y ';' para que Excel en Windows abra bien tildes y columnas
    with open(ruta, "w", newline="", encoding="utf-8-sig") as archivo:
        escritor = csv.DictWriter(archivo, delimiter=";",
                                  fieldnames=["documento", "apellidos", "nombre", "ciudad"])
        escritor.writeheader()
        escritor.writerows(filas)

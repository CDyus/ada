"""Búsqueda lineal (sobre la lista) y binaria (sobre arreglo ordenado)."""


def busqueda_lineal(lista, documento):
    """Retorna (nodo o None, nodos revisados)."""
    pasos = 0
    actual = lista.cabeza
    while actual is not None:
        pasos += 1
        if actual.cliente["documento"] == documento:
            return actual, pasos
        actual = actual.siguiente
    return None, pasos


def busqueda_binaria(arreglo, objetivo):
    """Retorna (índice o -1, elementos centrales revisados). Requiere orden ascendente."""
    inicio, fin, pasos = 0, len(arreglo) - 1, 0
    while inicio <= fin:
        medio = (inicio + fin) // 2
        pasos += 1
        if arreglo[medio] == objetivo:
            return medio, pasos
        if arreglo[medio] < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1
    return -1, pasos

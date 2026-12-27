"""Evidencia empírica: pasos medidos vs predicción teórica."""
import math
import random

from busquedas import busqueda_binaria, busqueda_lineal
from lista_doble import ListaDoble
from merge_sort import merge_sort

TAMANOS = [50, 100, 500, 1000, 5000, 10000]


def medir(n, azar):
    datos = list(range(0, 2 * n, 2))  # ya ordenados; los impares no existen
    lista = ListaDoble({"documento": d} for d in datos)
    peor_lineal = busqueda_lineal(lista, -1)[1]
    muestra = azar.choices(datos, k=500)
    prom_lineal = sum(busqueda_lineal(lista, d)[1] for d in muestra) / len(muestra)
    peor_binaria = max(busqueda_binaria(datos, d)[1] for d in datos)
    desordenados = azar.sample(datos, n)
    contador = [0]
    merge_sort(desordenados, contador=contador)
    return (n, round(prom_lineal), peor_lineal, peor_binaria,
            math.floor(math.log2(n)) + 1, contador[0], round(n * math.log2(n)))


def ejecutar():
    azar = random.Random(2026)
    return [medir(n, azar) for n in TAMANOS]


def imprimir():
    titulos = ("n", "Lin.prom", "Lin.peor", "Bin.peor", "log2(n)+1", "Merge comp", "n*log2(n)")
    print(" ".join(f"{t:>10}" for t in titulos))
    for fila in ejecutar():
        print(" ".join(f"{v:>10}" for v in fila))


if __name__ == "__main__":
    imprimir()

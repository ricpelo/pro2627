from typing import Iterator, Iterable
from functools import reduce
from operator import add

# Ejercicio 1:

precios = [10.00, 25.50, 14.99, 88.00]

def precios_iva_incluido(precios: Iterable[float]) -> Iterator[float]:
    return map(lambda p: round(p * 1.21, 2), precios)

# Ejercicio 2:

precios = [10.00, 25.50, 14.99, 88.00]
descuentos = [0.10, 0.25, 0.50, 0.30]

def precios_con_descuento(precios: Iterable[float], descuentos: Iterable[float]) -> Iterator[float]:
    return map(lambda p, d: round(p * (1 - d), 2), precios, descuentos)

# Ejercicio 3:

notas = [("Antonio", 7.5), ("Pepe", 3.4), ("María", 9.4), ("Andrés", 8.2)]

def calificaciones(notas: Iterable[tuple[str, float]]) -> Iterator[float]:
    return map(lambda t: t[1], notas)

def aprobados(notas: Iterable[tuple[str, float]]) -> Iterator[tuple[str, float]]:
    return filter(lambda t: t[1] >= 4.5, notas)

def contador(flujo: Iterable) -> int:
    return reduce(lambda acc, _: acc + 1, flujo, 0)

def sumador(flujo: Iterable[float]) -> float:
    return reduce(add, flujo, 0)

def media(flujo: Iterable[float]) -> float:
    print(sumador(flujo), contador(flujo))

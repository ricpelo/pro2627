def cuadrado(n: int) -> list[list[int]]:
    """
    Devuelve un cuadrado de n x n, con todos los números del 1 al n
    sin repetir ninguno en ninguna fila o columna.
    
    >>> cuadrado(3)
    [[1, 2, 3], [3, 1, 2], [2, 3, 1]]
    """
    fila = list(range(1, n + 1))
    res = [fila]
    i = 2
    while i <= n:
        fila = fila[-1:] + fila[:-1]
        res.append(fila)
        i += 1
    return res

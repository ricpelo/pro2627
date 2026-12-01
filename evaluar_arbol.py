def evaluar_arbol(exp: list|int) -> int:
    """
    >>> evaluar_arbol(["+", ["*", 2, 3], 5])
    11
    >>> evaluar_arbol(["+", ["-", 4, ["*", 2, 3]], 5])
    3
    """
    if type(exp) == int:
        return exp
    ...
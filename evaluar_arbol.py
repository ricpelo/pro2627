def evaluar_arbol(exp: list|int) -> int:
    """
    >>> evaluar_arbol(["+", ["*", 2, 3], 5])
    11
    >>> evaluar_arbol(["+", ["-", 4, ["*", 2, 3]], 5])
    3
    """
    if type(exp) == int:
        return exp
    op, op1, op2 = exp
    op1 = evaluar_arbol(op1)
    op2 = evaluar_arbol(op2)
    match op:
        case '+': return op1 + op2
        case '-': return op1 - op2
        case '*': return op1 * op2
        case _: raise ValueError('Operador incorrecto')

SOLUCION = "INFORMATICA"

def ahorcado(intento: str) -> None:
    """
    Juega un turno del juego del ahorcado.
    
    >>> ahorcado('MANZANA')
    _N___MA___A
    >>> ahorcado('MATEMATICAS')
    I____MATICA
    >>> ahorcado('INFORMATICA')
    ¡Enhorabuena!
    """
    if intento == SOLUCION:
        print("¡Enhorabuena!")
        return
    i = 0
    while i < len(SOLUCION):
        c = SOLUCION[i]
        print(c if c in intento else '_', end='')
        i += 1
    print()
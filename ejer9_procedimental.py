"""
Escribir una función disparar(tablero, fila, columna) que reciba
una matriz 2D (lista de listas) que representa un tablero de
Hundir la Flota, donde:
- "~" es agua.
- "B" es un barco.
- "X" es barco tocado y "O" es un disparo fallido
  (agua en la que se ha disparado previamente).
La función debe comprobar las coordenadas, de forma que:
- Si están fuera de los límites del tablero, imprime
  "Coordenada incorrecta".
- Si hay "B", lo cambia a "X" e imprime "¡Tocado!".
- Si hay "~", lo cambia a "O" e imprime "Agua".
- Si ya se había disparado ahí ("X" o "O"), imprime
  "Ya disparaste aquí".
"""

def disparar(tablero: list[list[str]], fila: int, columna: int) -> None:
    """Simula un disparo en el juego de Hundir la Flota."""
    try:
        celda = tablero[fila][columna]
        match celda:
            case 'B':
                tablero[fila][columna] = 'X'
                print('¡Tocado!')
            case '~':
                tablero[fila][columna] = 'O'
                print('Agua')
            case _:
                print("Ya disparaste aquí")
    except IndexError:
        print("Coordenada incorrecta")


def test_disparar(capsys):
    t = [
        list('~B~~'),
        list('~B~B'),
        list('~O~X'),
        list('O~~~')
    ]

    disparar(t, 5, 3)
    
    captura = capsys.readouterr()
    assert captura.out == 'Coordenada incorrecta\n'
    # assert t[1][3] == 'X'

    
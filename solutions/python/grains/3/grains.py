"""Contador de Granos """
def square(number):
    if number > 64 or number < 1:
        raise ValueError("square must be between 1 and 64")
    if number in {1, 2}:
        return number
    indice = 2
    resultado = 2
    while indice != number:
        resultado = resultado + resultado
        indice = indice + 1
    return resultado

def total():
    return 18446744073709551615

def is_armstrong_number(number):
    numero_string = str(number)
    indice = len(numero_string) 
    if indice == 1:
        return True
    contador = 0
    suma = 0
    while indice > contador:
        numer_suma = int(numero_string[contador])
        suma = numer_suma**indice + suma
        contador = contador + 1
    return suma == number

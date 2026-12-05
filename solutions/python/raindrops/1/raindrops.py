def convert(number):
    texto = ""
    if number%3 == 0:
        texto = texto + "Pling"
    if number % 5 == 0:
        texto = texto + "Plang"
    if number % 7 == 0:
        texto = texto + "Plong"
    if len(texto) == 0:
        return str(number)
    return texto

def steps(number):
    if number <= 0:
        raise ValueError("Only positive integers are allowed")
    pasos = 0
    numero_dividido = number
    while numero_dividido != 1:
        if numero_dividido%2 == 0:
            pasos = pasos + 1
            numero_dividido = numero_dividido/2
        else:
            pasos = pasos + 1
            numero_dividido = (numero_dividido*3) + 1
    return pasos

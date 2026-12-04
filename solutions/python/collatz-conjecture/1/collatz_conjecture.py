def steps(number):
    if number <= 0:
        raise ValueError("Only positive integers are allowed")
    pasos = 0
    numeroDividido = number
    while numeroDividido != 1:
        if numeroDividido%2 == 0:
            pasos = pasos + 1
            numeroDividido = numeroDividido/2
        else:
            pasos = pasos + 1
            numeroDividido = (numeroDividido*3) + 1
    return pasos

import math


def suma(c1, c2):
    real = c1[0] + c2[0]
    imaginarios = c1[1] + c2[1]
    return (real, imaginarios)


def multi(c1, c2):
    real = (c1[0] * c2[0]) - (c1[1] * c2[1])
    imag = (c1[0] * c2[1]) + (c2[0] * c1[1])
    return (real, imag)


def resta(c1, c2):
    real = c1[0] - c2[0]
    imagi = c1[1] - c2[1]
    return (real, imagi)


def division(c1, c2):
    real = (c1[0] * c2[0] + c1[1] * c2[1]) / (c2[0] ** 2 + c2[1] ** 2)
    imag = (c2[0] * c1[1] - c1[0] * c2[1]) / (c2[0] ** 2 + c2[1] ** 2)
    return (real, imag)


def modulo(c1, c2):
    real = (c1[0] ** 2 + c1[1] ** 2) ** (1 / 2)
    imag = (c2[0] ** 2 + c2[1] ** 2) ** (1 / 2)
    return (real, imag)


def conjugado(c1, c2):
    real = (c1[0], -c1[1])
    imag = (c2[0], -c2[1])
    return (real, imag)


def polar(c1, c2):
    real = (c1[0] ** 2 + c1[1] ** 2) ** (1 / 2)
    theta1 = math.atan2(c1[1], c1[0])
    imag = (c2[0] ** 2 + c2[1] ** 2) ** (1 / 2)
    theta2 = math.atan2(c2[1], c2[0])
    return ((real, theta1), (imag, theta2))


def cartesiano(c1, c2):
    real = c1[0] * math.cos(c1[1])
    imag = c1[0] * math.sin(c1[1])
    real2 = c2[0] * math.cos(c2[1])
    imag2 = c2[0] * math.sin(c2[1])
    return ((real, imag), (real2, imag2))


def retornarfasennumcomplejo(c1, c2):
    fase1 = math.atan2(c1[1], c1[0])
    fase2 = math.atan2(c2[1], c2[0])
    return (fase1, fase2)


if __name__ == "__main__":
    print(suma((3, -2), (4, 5)))
    print(multi((3, -2), (4, 5)))
    print(resta((3, -2), (4, 5)))
    print(division((3, -2), (4, 5)))
    print(modulo((3, -2), (4, 5)))
    print(conjugado((3, -2), (4, 5)))
    print(polar((3, -2), (4, 5)))
    print(cartesiano((3, -2), (4, 5)))
    print(retornarfasennumcomplejo((3, -2), (4, 5)))

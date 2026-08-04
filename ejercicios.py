import math

def suma(c1,c2):
    real = c1[0] + c2[0]
    imaginarios = c1[1] + c2[1]

    return (real, imaginarios)

print(suma((3,-2),(4,5)))

def multi(c1,c2):
    real = (c1[0]*c2[0]) - (c1[1]*c2[1])
    imag = (c1[0]*c2[1]) + (c2[0]*c1[1])

    return (real,imag)
print(multi((3,-2),(4,5)))

def resta(c1,c2):
    real = c1[0] - c2[0]
    imagi = c1[1] - c2[1]

    return (real,imagi)
print(resta((3,-2),(4,5)))

def division(c1,c2):
    real = (c1[0]*c2[0] + c1[1]*c2[1]) / (c2[0]**2 + c2[1]**2)
    imag = (c2[0]*c1[1] - c1[0]*c2[1]) / (c2[0]**2 + c2[1]**2)

    return (real, imag)
print (division((3,-2),(4,5)))

def modulo(c1,c2):
    real = (c1[0]**2 + c1[1]**2)**(1/2)
    imag = (c2[0]**2 + c2[1]**2)**(1/2)

    return (real, imag)
print(modulo((3,-2),(4,5)))

def conjugado(c1,c2):
    real = (c1[0], -c1[1])
    imag = (c2[0], -c2[1])

    return (real, imag)
print(conjugado((3,-2),(4,5)))

def polar(c1,c2):
    import math
    real = (c1[0]**2 + c1[1]**2)**(1/2)
    theta1 = math.atan2(c1[1], c1[0])
    imag = (c2[0]**2 + c2[1]**2)**(1/2)
    theta2 = math.atan2(c2[1], c2[0])

    return ((real, theta1), (imag, theta2))
print(polar((3,-2),(4,5)))

def cartesiano(c1,c2):
    import math
    real = c1[0] * math.cos(c1[1])
    imag = c1[0] * math.sin(c1[1])
    real2 = c2[0] * math.cos(c2[1])
    imag2 = c2[0] * math.sin(c2[1])

    return ((real, imag), (real2, imag2))
print(cartesiano((3,-2),(4,5)))

def retornarfasennumcomplejo(c1,c2):
    import math
    fase1 = math.atan2(c1[1], c1[0])
    fase2 = math.atan2(c2[1], c2[0])

    return (fase1, fase2)
print(retornarfasennumcomplejo((3,-2),(4,5)))

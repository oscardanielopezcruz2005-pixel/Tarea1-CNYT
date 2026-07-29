def suma(c1,c2):
    real = c1[0] + c2[1]
    imaginarios = c1[0] + c2[1]

    return (real,imaginarios)

print(suma((3,-2),(4,5)))

def multi(c1,c2):
    real = (c1[0]*c2[0]) - (c1[1]*c2[1])
    imag = (c1[0]*c2[1]) + (c2[0]*c1[1])

    return (real,imag)
print(multi((3,-2),(4,5)))




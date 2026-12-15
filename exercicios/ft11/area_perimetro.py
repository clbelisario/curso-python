l1 = float(input('Introduza o valor do lado'))

def areaperimetro(lado):
    area = lado*lado
    perimetro =4*lado
    return area, perimetro

a1 , p1 = areaperimetro(l1)

print('area =', a1, 'perimetro =', p1)

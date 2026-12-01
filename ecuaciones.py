import math
import cmath

def validar_coeficientes():
    while True:
        try:
            a = float
            if a == 0:
                    print("ErrorSyntax. a no puede ser 0")
                    continue
            b = float
            c = float
            return a, b, c
        except ValueError:
             print("ErrorSyntax")

#funcion para calcular_raices con coeficientes "a" "b" "c" y la ecuacion cuadratica ax^2 + bx + c = 0 
def calcular_raices(a, b, c):
    resultado = b**2 - 4*a*c
    print(resultado)

    if resultado > 0:
         print("Dos raices reales distintas")
         raiz1 = (-b + math.sqrt(resultado)) / (2*a)
         raiz2 = (-b - math.sqrt(resultado)) / (2*a)
         print(f"x1 = {raiz1}")
         print(f"x2 = {raiz2}")

    elif resultado == 0:
         print("Una raiz doble")
         raiz = -b / (2*a)
         print(f"x = {raiz}")

    elif resultado < 0:
         print("Sin soluciones reales (o complejas)")
         parteReal = -b / (2*a)
         parteImagin = math.sqrt(abs(resultado)) / (2*a)
         print(f"x1 = {parteReal} + {parteImagin}i")
         print(f"x2 = {parteReal} - {parteImagin}i")


#funcion para calcular_vertices
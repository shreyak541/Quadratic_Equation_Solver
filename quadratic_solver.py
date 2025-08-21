import math

def quadratic_equation_solver(a, b, c):
    d = b**2 - 4*a*c
    
    if d > 0:
        root1 = (-b + math.sqrt(d)) / (2*a)
        root2 = (-b - math.sqrt(d)) / (2*a)
        return f"Two Real Roots: {root1} and {root2}"
    elif d == 0:
        root = -b / (2*a)
        return f"One Real Root: {root}"
    else:
        real = -b / (2*a)
        imag = math.sqrt(-d) / (2*a)
        return f"Complex Roots: {real} + {imag}i and {real} - {imag}i"

print("                 Quadratic Equation Solver                  ")
print("------------------------------------------------------------")

a = float(input("\nEnter coefficient of x^2: "))
b = float(input("\nEnter coefficient of x: "))
c = float(input("\nEnter constant: "))

print(quadratic_equation_solver(a, b, c))

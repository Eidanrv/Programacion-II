import math
class EcuacionLineal:
    def __init__(self, a, b, c):
        self.__a = a
        self.__b = b
        self.__c = c
    def getDiscriminante(self):
        return self.__b ** 2 - 4 * self.__a * self.__c
    def getRaiz1(self):
        discriminante = self.getDiscriminante()
        if discriminante >= 0:
            return (-self.__b + math.sqrt(discriminante)) / (2 * self.__a)
        else:
            return 0
    def getRaiz2(self):
        discriminante = self.getDiscriminante()
        if discriminante >= 0:
            return (-self.__b - math.sqrt(discriminante)) / (2 * self.__a)
        else:
            return 0
def main():
    print("Ingrese los coeficientes de la ecuación cuadrática ax^2 + bx + c = 0")
    valores = input("Ingrese a, b, c: ").split()
    a, b, c = [float(x) for x in valores]
    ecuacion = EcuacionLineal(a, b, c)
    discriminante = ecuacion.getDiscriminante()
    """print(f"Discriminante: {discriminante}")"""

    if discriminante > 0:
        print(f"La ecuación tiene dos raíces {ecuacion.getRaiz1():.6f} y {ecuacion.getRaiz2():.5f}")
    elif discriminante == 0:
        print(f"La ecuación tiene una raíz {int(ecuacion.getRaiz1())}")
    else:
        print("La ecuación no tiene raíces reales")


if __name__ == "__main__":
    main()
"diagrama UML"
"""
+-----------------------+
|    EcuacionLineal     |
+-----------------------+
| - __a: float          |
| - __b: float          |
| - __c: float          |
+-----------------------+
| + __init__(a,b,c)     |
| + getDiscriminante() -> float |
| + getRaiz1() -> float |
| + getRaiz2() -> float |
+-----------------------+
"""


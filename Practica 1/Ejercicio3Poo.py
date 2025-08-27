import math

class Estadistica:
    def __init__(self, datos):
        self.datos = datos

    def promedio(self):
        return sum(self.datos) / len(self.datos)

    def desviacion(self):
        prom = self.promedio()
        suma_cuadrados = sum((x - prom) ** 2 for x in self.datos)
        return math.sqrt(suma_cuadrados / (len(self.datos) - 1))

def main():
    numeros = list(map(float, input("Ingresa 10 números separados por espacios: ").split()))

    # Verificar que se ingresaron exactamente 10 números
    if len(numeros) != 10:
        print("Debes ingresar exactamente 10 números.")
        return

    estadistica = Estadistica(numeros)
    print(f"El promedio es {estadistica.promedio():.2f}")
    print(f"La desviación estandard es {estadistica.desviacion():.5f}")

if __name__ == "__main__":
    main()
"""
-------------------------
|      Estadistica       |
-------------------------
| - datos: list[float]   |
-------------------------
| + __init__(datos)      |
| + promedio() -> float  |
| + desviacion() -> float|
-------------------------
"""


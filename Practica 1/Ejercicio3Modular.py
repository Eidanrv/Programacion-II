import math
def promedio(datos):
    return sum(datos) / len(datos)
def desviacion(datos):
    prom = promedio(datos)
    suma_cuadrados = sum((x - prom) ** 2 for x in datos)
    return math.sqrt(suma_cuadrados / (len(datos) - 1))

def main():
    numeros = list(map(float, input("Ingresa 10 numeros con espacios: ").split()))

    print(f"El promedio es {promedio(numeros):.2f}")
    print(f"La desviación estandard es {desviacion(numeros):.5f}")

if __name__ == "__main__":
    main()

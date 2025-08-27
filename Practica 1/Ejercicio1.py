class EcuacionLineal:
    def __init__(self,a,b,c,d,e,f):
        self.__a=a
        self.__b=b
        self.__c=c
        self.__d=d
        self.__f=f
        self.__e=e
    @property
    def a(self):
        return self.__a
    @property
    def b(self):
        return self.__b
    @property
    def c(self):
        return self.__c
    @property
    def d(self):
        return self.__d
    @property
    def f(self):
        return self.__f
    def tieneSolucion(self):
        if (self.__a*self.__d)-(self.__b*self.c)!=0:
            return True
        else:
            return False
    def  getX(self):
        x=((self.__e*self.__d)-(self.__b*self.__f))/((self.__a*self.__d)-(self.__b*self.c))
        return x
    def  getY(self):
        y=((self.__a*self.__f)-(self.__e*self.__c))/((self.__a*self.__d)-(self.__b*self.c))
        return y
"""
+--------------------------------------+
|           EcuacionLineal             |
+--------------------------------------+
| - __a : float                        |
| - __b : float                        |
| - __c : float                        |
| - __d : float                        |
| - __e : float                        |
| - __f : float                        |
+--------------------------------------+
| + a() : float                        |
| + b() : float                        |
| + c() : float                        |
| + d() : float                        |
| + f() : float                        |
| + tieneSolucion() : bool             |
| + getX() : float                     |
| + getY() : float                     |
+--------------------------------------+

"""

def main():
    print("Resolver sistema de ecuaciones lineales:")
    valores = input("Ingrese a, b, c, d, e, f: ").split()
    a, b, c, d, e, f = [float(x) for x in valores]

    ecuacion = EcuacionLineal(a, b, c, d, e, f)

    if ecuacion.tieneSolucion():
        x = ecuacion.getX()
        y = ecuacion.getY()
        print(f"x = {x}, y = {y}")
    else:
        print("La ecuación no tiene solución.")

if __name__ == "__main__":
    main()

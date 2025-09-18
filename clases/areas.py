class Areas:
    def __init__(self):
        self.base = 0
        self.altura = 0

    def leer_datos(self, figura):
        print(f"\n🔹 Ingresar datos para {figura}:")
        self.base = float(input("Introduce la base (o lado): "))
        self.altura = float(input("Introduce la altura: "))

    def area_cuadrado(self):
        return self.base * self.altura

    def area_triangulo(self):
        return (self.base * self.altura) / 2
    
    def area_circulo(self):
        import math
        return math.pi * (self.base ** 2)

    def mostrar_resultado(self, figura):
        if figura == "cuadrado":
            area = self.area_cuadrado()
        elif figura == "triángulo":
            area = self.area_triangulo()
        elif figura=="circulo":
            area = self.area_circulo()
        print(f"El área del {figura} es: {area:.2f} unidades cuadradas")


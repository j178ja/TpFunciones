#4. Crear dos funciones: calcular_area_circulo(radio) que reciba el radio como parametro y 
#devuelva el area del circulo. calcular_perimetro_circulo(radio) que reciba el radio como parámetro y
# devuelva el perímetro del círculo. Solicitar el radio al usuario y llamar ambas funciones para mostrar los resultados.

def calcular_area_circulo(radio):
    """Calcula el area de un circulo dado su radio."""
    import math
    area = math.pi * radio ** 2
    return area

def calcular_perimetro_circulo(radio):
    """Calcula el perimetro de un circulo dado su radio."""
    import math
    perimetro = 2 * math.pi * radio
    return perimetro

def main():
    """Funcion principal que solicita el radio y muestra el area y perimetro del circulo."""
    try:
        radio = float(input("Ingrese el radio del circulo: "))
        if radio < 0:
            print("El radio no puede ser negativo.")
            return
        area = calcular_area_circulo(radio)
        perimetro = calcular_perimetro_circulo(radio)
        print(f"El area del circulo con radio {radio} es: {area:.2f}")
        print(f"El perimetro del circulo con radio {radio} es: {perimetro:.2f}")
    except ValueError:
        print("Por favor, ingrese un valor numerico valido para el radio.")
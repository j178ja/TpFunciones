#10.Crear una función llamada calcular_promedio(a, b, c) que reciba
#tres números como parámetros y devuelva el promedio de ellos.
#Solicitar los números al usuario y mostrar el resultado usando esta
#función.

def calcular_promedio(a, b, c):
    """Calcula el promedio de tres numeros."""
    promedio = (a + b + c) / 3
    return promedio

def main():
    """Funcion principal que solicita tres numeros y muestra el promedio."""
    try:
        num1 = float(input("Ingrese el primer numero: "))
        num2 = float(input("Ingrese el segundo numero: "))
        num3 = float(input("Ingrese el tercer numero: "))
        
        promedio = calcular_promedio(num1, num2, num3)
        print(f"El promedio de {num1}, {num2} y {num3} es: {promedio}")
    except ValueError:
        print("Por favor, ingrese valores numericos validos.")
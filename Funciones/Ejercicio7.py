#7. Crear una función llamada operaciones_basicas(a, b) que reciba
#dos números como parámetros y devuelva una tupla con el resultado de sumarlos, restarlos, multiplicarlos y dividirlos.
#Mostrar los resultados de forma clara.

def operaciones_basicas(a, b):
    """Realiza operaciones basicas entre dos numeros y devuelve los resultados en una tupla."""
    suma = a + b
    resta = a - b
    multiplicacion = a * b
    division = a / b if b != 0 else "Indefinido (no se puede dividir por cero)"
    return (suma, resta, multiplicacion, division)

def main():
    """Funcion principal que solicita dos numeros y muestra los resultados de las operaciones basicas."""
    try:
        num1 = float(input("Ingrese el primer numero: "))
        num2 = float(input("Ingrese el segundo numero: "))
        
        resultados = operaciones_basicas(num1, num2)
        print(f"Resultados de las operaciones basicas entre {num1} y {num2}:")
        print(f"Suma: {resultados[0]}")
        print(f"Resta: {resultados[1]}")
        print(f"Multiplicacion: {resultados[2]}")
        print(f"Division: {resultados[3]}")
    except ValueError:
        print("Por favor, ingrese valores numericos validos.")
#6. Crear una función llamada tabla_multiplicar(numero) que reciba un
#número como parámetro y imprima la tabla de multiplicar de ese
#número del 1 al 10. Pedir al usuario el número y llamar a la función.

def tabla_multiplicar(numero):
    """Imprime la tabla de multiplicar del numero dado del 1 al 10."""
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")

def main():
    """Funcion principal que solicita un numero y muestra su tabla de multiplicar."""
    try:
        numero = int(input("Ingrese un numero para ver su tabla de multiplicar: "))
        tabla_multiplicar(numero)
    except ValueError:
        print("Por favor, ingrese un valor numerico valido.")
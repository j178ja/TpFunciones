#9. Crear una función llamada celsius_a_fahrenheit(celsius) que reciba
#una temperatura en grados Celsius y devuelva su equivalente en
#Fahrenheit. Pedir al usuario la temperatura en Celsius y mostrar el
#resultado usando la función

def celsius_a_fahrenheit(celsius):
    """Convierte grados Celsius a Fahrenheit."""
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

def main():
    """Funcion principal que solicita temperatura en Celsius y muestra la conversion a Fahrenheit."""
    try:
        celsius = float(input("Ingrese la temperatura en grados Celsius: "))
        fahrenheit = celsius_a_fahrenheit(celsius)
        print(f"{celsius} grados Celsius son equivalentes a {fahrenheit:.2f} grados Fahrenheit.")
    except ValueError:
        print("Por favor, ingrese un valor numerico valido para la temperatura.")
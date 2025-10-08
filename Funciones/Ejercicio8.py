#8. Crear una función llamada calcular_imc(peso, altura) que reciba el
#peso en kilogramos y la altura en metros, y devuelva el índice de
#masa corporal (IMC). Solicitar al usuario los datos y llamar a la función para mostrar el resultado con dos decimales.

def calcular_imc(peso, altura):
    """Calcula el indice de masa corporal (IMC) dado el peso en kg y la altura en metros."""
    imc = peso / (altura ** 2)
    return round(imc, 2)

def main():
    """Funcion principal que solicita peso y altura, y muestra el IMC."""
    try:
        peso = float(input("Ingrese su peso en kilogramos: "))
        altura = float(input("Ingrese su altura en metros: "))
        if peso <= 0 or altura <= 0:
            print("El peso y la altura deben ser valores positivos.")
            return
        imc = calcular_imc(peso, altura)
        print(f"Su indice de masa corporal (IMC) es: {imc:.2f}")
    except ValueError:
        print("Por favor, ingrese valores numericos validos para el peso y la altura.")
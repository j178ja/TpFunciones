#5. Crear una función llamada segundos_a_horas(segundos) que reciba
#una cantidad de segundos como parámetro y devuelva la cantidad
#de horas correspondientes. Solicitar al usuario los segundos y mostrar el resultado usando esta función.

def segundos_a_horas(segundos):
    """Convierte segundos a horas."""
    horas = segundos / 3600
    return horas

def main():
    """Funcion principal que solicita segundos y muestra la conversion a horas."""
    try:
        segundos = int(input("Ingrese la cantidad de segundos: "))
        if segundos < 0:
            print("La cantidad de segundos no puede ser negativa.")
            return
        horas = segundos_a_horas(segundos)
        print(f"{segundos} segundos son equivalentes a {horas:.2f} horas.")
    except ValueError:
        print("Por favor, ingrese un valor numerico valido para los segundos.")
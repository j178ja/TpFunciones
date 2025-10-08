# 2. Crear una función llamada saludar_usuario(nombre) que reciba
# como parámetro un nombre y devuelva un saludo personalizado.
# Por ejemplo, si se llama con saludar_usuario("Marcos"), deberá devolver: “Hola Marcos!”. Llamar a esta función desde el programa
# principal solicitando el nombre al usuario.


def saludar_usuario(nombre):
    """Devuelve un saludo personalizado."""
    return f"Hola {nombre}!"

def main():
    """Funcion principal que solicita el nombre del usuario y muestra el saludo."""
    nombre = input("Por favor, ingrese su nombre: ").strip()
    if nombre:
        saludo = saludar_usuario(nombre)
        print(saludo)
    else:
        print("No se ingreso un nombre valido.")
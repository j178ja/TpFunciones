#3. Crear una funcion llamada informacion_personal(nombre, apellido,
#edad, residencia) que reciba cuatro parámetros e imprima: “Soy
#[nombre] [apellido], tengo [edad] anos y vivo en [residencia]”. Pedir los datos al usuario y llamar a esta funcion con los valores ingresados.

def informacion_personal(nombre, apellido, edad, residencia):
    """Imprime la informacion personal del usuario."""
    print(f"Soy {nombre} {apellido}, tengo {edad} anos y vivo en {residencia}.")

def main():
    """Funcion principal que solicita datos personales y muestra la informacion."""
    nombre = input("Ingrese su nombre: ").strip()
    apellido = input("Ingrese su apellido: ").strip()
    edad = input("Ingrese su edad: ").strip()
    residencia = input("Ingrese su lugar de residencia: ").strip()
    if nombre and apellido and edad.isdigit() and residencia:
        informacion_personal(nombre, apellido, edad, residencia)
    else:
        print("Por favor, ingrese datos validos.")
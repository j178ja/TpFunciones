# Programa principal que importa y ejecuta funciones de otros archivos

from Funciones.Ejercicio1 import imprimir_hola_mundo
from Funciones.Ejercicio2 import main as  main_ej2
from Funciones.Ejercicio3 import main as  main_ej3
from Funciones.Ejercicio4 import main as  main_ej4
from Funciones.Ejercicio5 import main as  main_ej5
from Funciones.Ejercicio6 import main as  main_ej6
from Funciones.Ejercicio7 import main as  main_ej7
from Funciones.Ejercicio8 import main as  main_ej8
from Funciones.Ejercicio9 import main as  main_ej9
from Funciones.Ejercicio10 import main as main_ej10

def main():
    """ Diccionario de llamada a funciones"""
    ejercicios = {
        "1": imprimir_hola_mundo ,                      # Llama a la funcion de ejercicio n 1
        "2": main_ej2,                                  # Llama a la funcion de ejercicio n 2
        "3": main_ej3,                                  # Llama a la funcion de ejercicio n 3
        "4": main_ej4,                                  # Llama a la funcion de ejercicio n 4
        "5": main_ej5,                                  # Llama a la funcion de ejercicio n 5
        "6": main_ej6,                                  # Llama a la funcion de ejercicio n 6
        "7": main_ej7,                                  # Llama a la funcion de ejercicio n 7
        "8": main_ej8,                                  # Llama a la funcion de ejercicio n 8
        "9": main_ej9,                                  # Llama a la funcion de ejercicio n 9
        "10":main_ej10                                  # Llama a la funcion de ejercicio n 10
    }

    while True:
        """ Muestra en pantalla menu de opciones"""
        print("\n" + "="*30)
        print("MENU EJERCICIOS")
        print("\n" + "="*30) # linea divisoria
        print("\nSeleccione el ejercicio que desea ejecutar (1-10)")
        print("1 - Imprimir Hola Mundo")                           
        print("2 - Saludar a usuario")                             
        print("3 - Informacion personal")                          
        print("4 - Calcular area y perimetro de circulo")          
        print("5 - Convertir segundos a horas")                    
        print("6 - Tabla de multiplicar")                          
        print("7 - Operaciones matematicas basicas")               
        print("8 - Calcular IMC")                                  
        print("9 - Convertir Celcius a Farenheit")                 
        print("10 - Calcular promedio")                            
        print("* escriba 'salir' para terminar.")                  
        opcion = input("→ ").strip().lower()

        if opcion == "salir":
            print("Saliendo")
            break
        #validacion  de entrada  verificando que sea una opcion del diccionario
        ejercicio = ejercicios.get(opcion)
        if ejercicio:
            ejercicio()
        else:
            print("Opción inválida, intente nuevamente.")

if __name__ == "__main__":
    main()

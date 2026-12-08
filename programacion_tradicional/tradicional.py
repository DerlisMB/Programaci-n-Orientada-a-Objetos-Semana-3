# ============================================================
# Programa 1: Programación Tradicional
# Gestión de mascotas usando solo variables y funciones
# ============================================================

def registrar_mascota():
    """
    Solicita al usuario los datos de la mascota por teclado
    y los retorna como un diccionario.
    """
    print("\n--- Registro de Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota (perro, gato, etc.): ")
    
    # Validamos que la edad sea un número entero
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en años): "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            break
        except ValueError:
            print("Por favor ingrese un número válido para la edad.")
    
    # Guardamos los datos en un diccionario
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }
    return mascota


def mostrar_informacion(mascota):
    """
    Recibe los datos de la mascota y los muestra de forma organizada.
    """
    print("\n========================================")
    print("       INFORMACIÓN DE LA MASCOTA")
    print("========================================")
    print(f"Nombre : {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad   : {mascota['edad']} años")
    print("========================================\n")


def hacer_sonido(especie):
    """
    Muestra un sonido aproximado según la especie de la mascota.
    """
    especie = especie.lower()
    if "perro" in especie or "dog" in especie:
        print("¡Guau guau!")
    elif "gato" in especie or "cat" in especie:
        print("¡Miau miau!")
    elif "pájaro" in especie or "ave" in especie or "bird" in especie:
        print("¡Pío pío!")
    else:
        print("La mascota hace un sonido característico de su especie.")


def main():
    """
    Función principal del programa tradicional.
    """
    print("========================================")
    print("  SISTEMA DE GESTIÓN DE MASCOTAS")
    print("  (Programación Tradicional)")
    print("========================================")
    
    # Registramos una mascota
    mascota1 = registrar_mascota()
    
    # Mostramos su información
    mostrar_informacion(mascota1)
    
    # Hacemos que "suene"
    print(f"{mascota1['nombre']} dice: ", end="")
    hacer_sonido(mascota1['especie'])
    
    # Opcional: registrar una segunda mascota
    print("\n¿Desea registrar otra mascota? (s/n): ", end="")
    respuesta = input().lower()
    
    if respuesta == "s" or respuesta == "si":
        mascota2 = registrar_mascota()
        mostrar_informacion(mascota2)
        print(f"{mascota2['nombre']} dice: ", end="")
        hacer_sonido(mascota2['especie'])
    
    print("\nPrograma finalizado. ¡Gracias!")


# Punto de entrada del programa
if __name__ == "__main__":
    main()
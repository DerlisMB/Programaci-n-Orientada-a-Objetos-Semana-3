# ============================================================
# Programa 2: Programación Orientada a Objetos
# ============================================================

from mascota import Mascota


def main():
    print("========================================")
    print("  SISTEMA DE GESTIÓN DE MASCOTAS")
    print("  (Programación Orientada a Objetos)")
    print("========================================")

    # Creación de objetos
    mascota1 = Mascota(nombre="Oso", especie="Perro", edad=6)
    mascota2 = Mascota(nombre="Pochoclo", especie="Gato", edad=5)
    mascota3 = Mascota(nombre="Helios Prime", especie="Pájaro", edad=1)

    # Uso de los métodos
    print("\n--- Primera mascota ---")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    print("\n--- Segunda mascota ---")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

    print("\n--- Tercera mascota ---")
    mascota3.mostrar_informacion()
    mascota3.hacer_sonido()

    print("\nPrograma finalizado. ¡Gracias!")


if __name__ == "__main__":
    main()

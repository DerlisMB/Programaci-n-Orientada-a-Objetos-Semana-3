# ============================================================
# Clase Mascota
# ============================================================

class Mascota:
    """
    Clase que representa una mascota.
    
    Atributos:
        nombre (str): Nombre de la mascota
        especie (str): Especie de la mascota
        edad (int): Edad de la mascota en años
    """

    def __init__(self, nombre, especie, edad):
        """
        Constructor de la clase.
        Inicializa los atributos de la mascota.
        """
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """
        Método que muestra la información de la mascota.
        """
        print("\n========================================")
        print("       INFORMACIÓN DE LA MASCOTA")
        print("========================================")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")
        print("========================================")

    def hacer_sonido(self):
        """
        Método que emite un sonido según la especie.
        """
        especie_lower = self.especie.lower()
        
        if "perro" in especie_lower or "dog" in especie_lower:
            sonido = "¡Guau guau!"
        elif "gato" in especie_lower or "cat" in especie_lower:
            sonido = "¡Miau miau!"
        elif "pájaro" in especie_lower or "ave" in especie_lower or "bird" in especie_lower:
            sonido = "¡Pío pío!"
        else:
            sonido = "hace un sonido característico de su especie."
        
        print(f"{self.nombre} dice: {sonido}")
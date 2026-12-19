# JUAN JOSE QUINTO CHAVEZ
# TAREA SEMANA 2
# PROGRAMACIÓN ORIENTADA A OBJETOS
# Mi primer modelo orientado a objetos


# 1. Definición de la clase
class Mascota:

    # 2. Constructor y atributos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # 3. Primer método
    def presentar(self):
        print("Hola, mi nombre es", self.nombre)
        print("Soy un(a)", self.especie)
        print("Tengo", self.edad, "años.")

    # 4. Segundo método
    def cumplir_anios(self):
        self.edad += 1
        print(self.nombre, "ha cumplido años.")
        print("Ahora tiene", self.edad, "años.")


# 5. Creación de objetos
mascota1 = Mascota("Demi", "Perro", 6)
mascota2 = Mascota("Luna", "Gato", 2)


# 6. Utilización de los objetos
print("===== INFORMACIÓN DE LA MASCOTA 1 =====")
mascota1.presentar()

print("\n===== INFORMACIÓN DE LA MASCOTA 2 =====")
mascota2.presentar()

print("\n===== ACTUALIZACIÓN DE EDAD =====")
mascota1.cumplir_anios()
mascota2.cumplir_anios()

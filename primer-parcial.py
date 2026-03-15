# 1. Crear un objeto llamado autoPrincipal con las propiedades:
# marca, modelo, ruedas.
# Además debe incluir los métodos arrancar() y frenar().
# Cada método debe mostrar en consola un mensaje usando la marca del auto.

class AutoPrincipal:
    def __init__(self, marca, modelo, ruedas):
        self.marca = marca
        self.modelo = modelo
        self.ruedas = ruedas

    def arrancar(self):
        print(self.marca + " arrancó")

    def frenar(self):
        print(self.marca + " frenó")

# Crear el objeto autoPrincipal
autoPrincipal = AutoPrincipal("Ford", "Mustang", 4)



# 2. Mostrar en consola el objeto autoPrincipal antes y después
# de modificar una de sus propiedades.
# Se debe cambiar la marca del vehículo por otra diferente.

print("Este es el Objeto antes de modificar:")
print("Marca:", autoPrincipal.marca)
print("Modelo:", autoPrincipal.modelo)
print("Ruedas:", autoPrincipal.ruedas)

# Modificar la propiedad marca
autoPrincipal.marca = "Ferrari"

print("Este es el Objeto después de modificar:")
print("Marca:", autoPrincipal.marca)
print("Modelo:", autoPrincipal.modelo)
print("Ruedas:", autoPrincipal.ruedas)



# 3. Crear una función constructora llamada Auto que permita
# generar objetos con las propiedades:
# marca, modelo, ruedas, year.
# También debe incluir los métodos arrancar() y frenar().

class Auto:
    def __init__(self, marca, modelo, ruedas, year):
        self.marca = marca
        self.modelo = modelo
        self.ruedas = ruedas
        self.year = year

    def arrancar(self):
        print(self.marca + " arrancó")

    def frenar(self):
        print(self.marca + " frenó")




# 4. Crear al menos 3 objetos usando la función constructora Auto.
# Cada auto debe tener valores diferentes en sus propiedades.

auto1 = Auto("BMW", "M4", 4, 2024)
auto2 = Auto("Audi", "R8", 4, 2017)
auto3 = Auto("Lexus", "LC500", 4, 2020)



# 5. Guardar los objetos creados en un arreglo llamado autos.
autos = [auto1, auto2, auto3]



# 6. Ejecutar los métodos arrancar() y frenar() en al menos
# 2 de los autos creados con la función constructora.

auto1.arrancar()
auto2.arrancar()

auto1.frenar()
auto2.frenar()



# 7. Mostrar en consola el arreglo completo autos.

print("Autos registrados:")

for auto in autos:
    print("Marca:", auto.marca, "Modelo:", auto.modelo, "Ruedas:", auto.ruedas, "Año:", auto.year)
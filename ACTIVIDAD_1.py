#Ejemplo 
#DEFINICION DE UNA CLASE
"""class estudiante:
    def __init__(self, nombre, edad, programa_formacion):
        self.nombre = nombre
        self.edad = edad
        self.programa_formacion = programa_formacion

    def mostrar_informacion(self):
        print(f"NOMBRE: {self.nombre}")
        print(f"EDAD: {self.edad}")
        print(f"PROGRAMA DE FORMACION: {self.programa_formacion}")

#CREACION DE UNA INSTANCIA DEL OBJETO
est1=estudiante("Laura Gomez", 20, "Programacion de sofware")
est2=estudiante("Clara Perez", 24, "Programacion de sofware")

#MOSTRAR INFORMACION
est1.mostrar_informacion()
est2.mostrar_informacion()"""""
        

#ACTIVIDAD: JUEGO "AVININA EL NUMERO"
"""class Juego:
    def __init__(self):
        self.intento = 0
        self.numero_secreto = 15

    def jugar(self):
        print("Adivina el numero del 1 al 20")

        while True:
            numero=int(input("Ingresa un numero "))
            self.intento +=1

            if numero <self.numero_secreto:
             print("El numero es mayor")
            elif numero>self.numero_secreto:
             print("El numero secreto es menor")
            else:
             print("Adivinaste el numero!!!")
             break
juego = Juego()
juego.jugar()"""

            
#GESTOR DE PRODUCTO
# class Productos:
#     def __init__(self, nombre, precio):
#         self.nombre = nombre
#         self.precio = precio
    
#     def mostrar(self):
#         print(f"PRODUCTO: {self.nombre}")
#         print(f"PRECIO: {self.precio}")

# class Gestor:
#     def __init__(self):
#         self.productos = []
    
#     def agregar (self, producto):
#         self.productos.append(producto)

#     def mostrar_todo (self):
#         if not self.productos:
#             print("No hay productos en la lista") 
#         else:
#             print("Lista de productos")
#             for P in self.productos:
#                 P.mostar()
# gestor = Gestor()

# nombre=input("Ingresa el nombre del producto ")
# precio=float(input("Ingresa el precio del producto "))

# P=Productos(nombre, precio)

# gestor.agregar(P)
# gestor.mostrar_todo()


#SISTEMA DE VOTACION
class Candidatos:
    def __init__(self, nombre):
        self.nombre = nombre
        self.votos = 0
    
class Votacion:
    def __init__(self):
        self.cadidatos = []

    def agregar (self, nombre):
        self.cadidatos.append(Candidatos(nombre))

    def votar (self, nombre):
        for c in self.cadidatos:
            if c.nombre == nombre:
                c.votos +=1

    def mostrar (self):
        for c in self.cadidatos:
            print(f"{c.nombre}: {c.votos} votos")

v = Votacion()

v.agregar("Felipe")
v.agregar("Ana")
v.agregar("Juan")

v.votar("Felipe")
v.votar("Ana")
v.votar("Juan")
v.mostrar()
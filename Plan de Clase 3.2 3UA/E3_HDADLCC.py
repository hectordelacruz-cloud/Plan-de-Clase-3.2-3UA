import pyfiglet
Titulo = pyfiglet.figlet_format("Hector")


from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTCYAN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# POO en Python
nom = (input("😎 Ingrese su nombre: "))

ape = (input("🤗 Ingrese su apellido: "))

carr = (input("💻 Ingrese su carrera: "))

class Persona():
    def __init__(self,nom,ape):
        self.nombre=nom
        self.apellido=ape

    def nombre_completo(self):
        print(self.nombre +" "+self.apellido)

class Estudiante(Persona):
    def __init__(self,nom,ape,carr):
        super().__init__(nom, ape)
        self.carrera=carr

    def mostrar_carrera(self):
        print(self.carrera)



Estudiante1=Estudiante(nom = nom, ape = ape, carr = carr)
Estudiante1.nombre_completo()
Estudiante1.mostrar_carrera()

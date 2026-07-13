
import pyfiglet
Titulo = pyfiglet.figlet_format("Hector")


from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTCYAN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# POO en Python
class Estudiante():
    def __init__(self, nombre, nota):
        self.nombre=nombre
        self.nota=nota

    def imprimir(self):
     print(f"😎  Nombre: {self.nombre} 📝 Nota: {self.nota}")

    def resultados(self):
        if self.nota >= 60:
            print("✅ Has APROBADO!")
        else:
            print("🙅‍♂️ Has REPROBADO!")

estudiante1=Estudiante("Hector" , 5)
estudiante1.imprimir()
estudiante1.resultados()

estudiante2=Estudiante("De La Cruz" , 60)
estudiante2.imprimir()
estudiante2.resultados()
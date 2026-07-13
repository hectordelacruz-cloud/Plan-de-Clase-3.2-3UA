import pyfiglet
Titulo = pyfiglet.figlet_format("Hector")


from colorama import init, Fore, Back, Style
init()
print(Fore.LIGHTCYAN_EX + Titulo + Style.RESET_ALL)
print(Fore.LIGHTWHITE_EX)

# POO en Python
class Fabrica():
    def __init__(self, llantas, color, precio):
        self._llantas=llantas
        self._color=color
        self._precio=precio

class Moto(Fabrica):
    def cantidad(self):
        print("🛞 La cantidad de llantas: {}🌈 El color es: {}🤑 El precio es: {}".format(self ._llantas, self._color, self._precio))

class Carro(Fabrica):
    def cantidad(self):
        print("🛞 La cantidad de llantas: {}🌈 El color es: {}🤑 El precio es: {}".format(self ._llantas, self._color, self._precio))
        print("OBJETO=moto")

moto1=Moto(2, "Gris", "Q160")
moto1.cantidad()

print("OBJETO=carro")

carro1=Carro(4 , "Negro", "Q600")
carro1.cantidad()
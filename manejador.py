import utilidades
from envio import Envio
import algoritmos
import principal

import pickle
import os


NAME_FILE = "envios-tp4.csv"

def buscar_existencia(nombre):
    return os.path.exists(nombre)

def crear_registro(direccion):

    if not buscar_existencia(NAME_FILE):
        print(f"\033[90mEl archivo '{NAME_FILE}' No existe!!!\033[00m")
        return

    arch = open(NAME_FILE)
    # Quito timestamp
    ts = arch.readline()

    # Quito encabezado
    encab = arch.readline()


    #Primero verifica si el archivo a crear ya existe
    if buscar_existencia(direccion):
        op = input(f"\n\n\033[93mEl archivo : {direccion} ya existe!!!\033[00m"
              f"\nSi continúa se borrará lo que tenía"
              f"\nContinuar? (S/N): ")


        if op.upper() == "N":
            print("\n\tEl archivo existente permanecerá sin cambios...\n\n")
            return

    m = open(direccion, "wb")

    for linea in arch:

        cont = linea.split(",")
        cp = cont[0]
        direccion = cont[1]
        tipo = int(cont[2])
        pago = int(cont[3])
        pais = utilidades.pais(cont[0])

        registro = Envio(cp, direccion, tipo, pago, pais)

        pickle.dump(registro, m)
    print("\033[92mArchivo creado con éxito...\033[0mm")
    arch.close()
    m.close()


def carga_manual(direccion):

    if not buscar_existencia(direccion):
        c = open(direccion, "wb")

    m = open(direccion, "ab")

    cp = input("Ingrese el Código postal (hasta 9 caracteres): ")
    n_cp = len(cp)
    while n_cp > 9 or n_cp == 0:
        print("Código postal inválido!!")
        cp = input("\nIngrese el Código postal (hasta 9 caracteres): ")
        n_cp = len(cp)

    direccion_real = input("Ingrese una dirección (nombre de calle y altura): ")+"."
    dir_valida = False
    while not dir_valida:
        direccion_real = input("Ingrese una dirección (nombre de calle y altura): ")+"."
        dir_valida = utilidades.control_direccion(direccion_real)

    tipo = int(input("Ingrese tipo de envío (de 0 a 6): "))
    while 6 < tipo or tipo < 0:
        tipo = int(input("Ingrese tipo de envío (de 0 a 6): "))

    pago = int(input("Ingrese forma de pago(1 o 2): "))
    while 2 < pago or pago < 1:
        pago = int(input("Ingrese forma de pago(1 o 2): "))

    pais = utilidades.pais(cp)

    registro = Envio(cp, direccion_real, tipo, pago, pais)

    pickle.dump(registro, m)
    m.close()


if __name__ == '__main__':

    crear_registro("envios-tp4.csv")

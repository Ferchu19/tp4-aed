
import manejador as man
import algoritmos as alg

FILE_BIN = "envios_bin.dat"


def menu():
    print("\n\n", "*" * 65)
    print("\n\t1- Crear registro")
    print("\t2- Cargar un envío")
    print("\t3- Listar envíos")
    print("\t4- Buscar por Código postal")
    print("\t5- Buscar por dirección")
    print("\t6- Cantida por tipo de envío y forma de pago")
    print("\t7- Cantidad total por cada tipo de envío y forma de pago")
    print("\t8- Montos menores al promedio")
    print("\t0- Salir\n")
    print("*" * 65)

    op = input("\t|Ingrese una opción: |")
    return op


def principal():
    op = -1

    while op != "0":
        op = menu()

        if op == "1":
            man.crear_registro(FILE_BIN)

        elif op == "2":
            man.carga_manual(FILE_BIN)

        elif op == "3":
            alg.listar_envios(FILE_BIN)

        elif op == "4":
            alg.buscar_por_cp(FILE_BIN)

        elif op == "5":
            alg.buscar_direccion(FILE_BIN)

        elif op == "6":
            alg.mostrar_matriz_conteo(FILE_BIN)

        elif op == "7":
            alg.mostrar_acumulado(FILE_BIN)

        elif op == "8":
            alg.listar_arreglo(FILE_BIN)

        elif op == "0":
            print("=" * 35)
            print("ADIÓS!!!")
            print("=" * 35)


if __name__ == '__main__':
    principal()

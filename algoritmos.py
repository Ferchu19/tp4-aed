import manejador as man
import pickle
import os
import io


def listar_envios(direccion):
    if not man.buscar_existencia(direccion):
        print(f"\033[91mEl archivo '{direccion}' No existe!!!\033[00m")
        return

    f = open(direccion, "rb")
    tam = os.path.getsize(direccion)
    cant_reg = 0
    while f.tell() < tam:
        regis = pickle.load(f)
        cant_reg += 1
        print(regis)
    f.close()
    print(cant_reg)


def buscar_por_cp(direccion):
    if not man.buscar_existencia(direccion):
        print(f"\033[91mEl archivo '{direccion}' No existe!!!\033[00m")
        return

    cp = input("Ingrese el Código postal que desea buscar: ")

    f = open(direccion, "rb")
    tam = os.path.getsize(direccion)
    cont_regis = 0
    while f.tell() < tam:
        cod_pos = pickle.load(f)
        if cod_pos.cp == cp:
            print(cod_pos)
            cont_regis += 1
    f.close()

    print("*" * 70)
    print(f"Fueron encontrados: {cont_regis} registros")
    print("*" * 70)


def buscar_direccion(direccion):
    if not man.buscar_existencia(direccion):
        print(f"\033[91mEl archivo '{direccion}' No existe!!!\033[00m")
        return

    dirc = input("Ingrese la dirección que desea buscar: ")+"."  # se agrega el punto por el formato cargado en el csv
    f = open(direccion, "rb")
    tam = os.path.getsize(direccion)
    while f.tell() < tam:
        cod_pos = pickle.load(f)
        if cod_pos.direccion == dirc:
            print(cod_pos)
            return
    f.close()

    print("*" * 70)
    print(f"No se encontraron coincidencias!!!")
    print("*" * 70)


def contador_tipo_pago(direccion):

    n = 7
    m = 2

    mat = [[0] * m for f in range(n)]

    if not man.buscar_existencia(direccion):
        print(f"\033[91mEl archivo '{direccion}' No existe!!!\033[00m")
        return

    f = open(direccion, "rb")
    tam = os.path.getsize(direccion)
    while f.tell() < tam:
        registro = pickle.load(f)
        fila = int(registro.tipo_envio)

        #Restamos 1 porque forma de pago(1 o 2) e indices de mat(0 o 1)

        columna = int(registro.forma_pago) - 1
        mat[fila][columna] += 1
    f.close()
    return mat


def mostrar_matriz_conteo(direccion):
    mat = contador_tipo_pago(direccion)
    for fila in range(len(mat)):
        for colum in range(len(mat[fila])):
            if mat[fila][colum] != 0:
                print(f"Tipo de envío: {fila}  ---------------  Forma de pago {colum + 1} cantidad: {mat[fila][colum]}")

    print("\n\n")


def acumulado_tipo_pago(direccion):
    mat_ref = contador_tipo_pago(direccion)
    acu_tipo = [0] * 7
    acu_forma = [0] * 2

    for fila in range(len(acu_tipo)):
        for colum in range(len(acu_forma)):
            acu_tipo[fila] += mat_ref[fila][colum]
            acu_forma[colum] += mat_ref[fila][colum]

    return acu_tipo, acu_forma


def mostrar_acumulado(direccion):
    acu_tipo, acu_forma = acumulado_tipo_pago(direccion)

    for i in range(len(acu_tipo)):
        print(f"Total por Tipo de {i}: {acu_tipo[i]}")

    print("\n\n")

    for j in range(len(acu_forma)):
        print(f"Total por forma de pago {j}: {acu_forma[j]}")


def importe_final(cp, pais, tipo, pago):
    # calcula importe final, tp2
    montos = (1100, 1800, 2450, 8300, 10900, 14300, 17900)
    inicial = montos[tipo]

    if pais == 'Bolivia' or pais == 'Paraguay' or (pais == 'Uruguay' and cp[0] == '1'):
        inicial = int(inicial * 1.2)
    elif pais == 'Chile' or (pais == 'Uruguay' and cp[0] != '1'):
        inicial = int(inicial * 1.25)
    elif pais == 'Brasil' and (cp[0] == '8' or cp[0] == '9'):
        inicial = int(inicial * 1.20)
    elif pais == 'Brasil' and (cp[0] == '0' or cp[0] == '1' or cp[0] == '2' or cp[0] == '3'):
        inicial = int(inicial * 1.25)
    elif pais == 'Brasil' and (cp[0] == '4' or cp[0] == '5' or cp[0] == '6' or cp[0] == '7'):
        inicial = int(inicial * 1.30)
    elif pais == 'Otro':
        inicial = int(inicial * 1.5)

    final = int(inicial)
    # Importe final a pagar
    if pago == 1:
        final = int(inicial * 0.9)

    return final


def calcular_promedio(monto_total, cantidad_env):
    if cantidad_env != 0:
        return int(monto_total / cantidad_env)
    return 0


def generar_arreglo(direccion):
    vect = []
    monto_total = 0
    cantidad_env = 0
    monto_env = 0

    if not man.buscar_existencia(direccion):
        print(f"\033[91mEl archivo '{direccion}' No existe!!!\033[00m")
        return

    f = open(direccion, "rb")
    tam = os.path.getsize(direccion)

    while f.tell() < tam:
        regis = pickle.load(f)
        monto_total += importe_final(regis.cp, regis.pais, regis.tipo_envio, regis.forma_pago)
        cantidad_env += 1

    prom = calcular_promedio(monto_total, cantidad_env)
    #print("PROMEDIO:", prom)

    f.seek(0, io.SEEK_SET)

    while f.tell() < tam:
        regis = pickle.load(f)
        monto_env = importe_final(regis.cp, regis.pais, regis.tipo_envio, regis.forma_pago)
        if monto_env > prom:
            vect.append(regis)
    f.close()

    return vect, prom


def shell_sort(vect):
    # ordenamiento shellsort
    n = len(vect)
    # intervalo, tomamos la mitad del arreglo
    h = n // 2

    while h > 0:
        for i in range(h, n):
            temp = vect[i]
            j = i
            while j >= h and vect[j - h].cp > temp.cp:
                vect[j] = vect[j - h]
                j -= h
            vect[j] = temp

        h //= 2


def listar_arreglo(direccion):
    arreglo, prom = generar_arreglo(direccion)
    shell_sort(arreglo)

    for regis in arreglo:
        print(regis)

    print(f"\n\n\033[93mPROMEDIO: {prom}\033[00m")

if __name__ == '__main__':
    path = "envios_bin.dat"

    #buscar_por_cp(path)
    #buscar_direccion(path)
    #contador_tipo_pago(path)
    #mostrar_matriz_conteo(path)
    #mostrar_acumulado(path)
    generar_arreglo(path)
    #listar_envios(path)
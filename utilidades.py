
def pais(cp):
    # devuelve pais segun codigo postal

    formato = ""
    for car in cp:
        if car.isdigit():
            formato += "N"
        elif car.isalpha():
            formato += "L"
        elif car == "-":
            formato += "-"

    if formato == "LNNNNLLL" and cp[0] != "O" and cp[0] != "I":
        return "Argentina"

    elif formato == "NNNN":
        return "Bolivia"

    elif formato == "NNNNN-NNN":
        return "Brasil"

    elif formato == "NNNNNNN":
        return "Chile"

    elif formato == "NNNNNN":
        return "Paraguay"

    elif formato == "NNNNN":
        return "Uruguay"

    else:
        return "Otro"


def control_direccion(cadena):

    solo_numero = True
    pal_num = 0

    for car in cadena:
        if car in " .":
            if solo_numero:
                pal_num += 1

            solo_numero = True

        else:
            if car.isalpha():
                solo_numero = False

    print(pal_num)
    return pal_num > 0


if __name__ == '__main__':
    print(control_direccion("san luis 456."))

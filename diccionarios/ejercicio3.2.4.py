def main():
    meses = {
        1: "enero",
        2: "febrero",
        3: "marzo",
        4: "abril",
        5: "mayo",
        6: "junio",
        7: "julio",
        8: "agosto",
        9: "septiembre",
        10: "octubre",
        11: "noviembre",
        12: "diciembre",
    }
    fecha = input().split("/")

    dia = fecha[0]
    anio= fecha[2]
    mes = int(fecha[1])

    mes_escrito = meses.get(mes)

    print(f"{dia} de {mes_escrito} de {anio}")



if __name__ == "__main__":
    main()

"""¿Por qué conviene que la clave sea el número 2 y no el texto "02"?
¿Qué parte del problema resuelve el diccionario y qué parte requiere validar la entrada?
¿Qué salida producirías para 31/13/2028 sin ocultar el error?"""
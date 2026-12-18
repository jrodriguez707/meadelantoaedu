import json
def mostrar_datos(diccionario) -> None:
    for usuario in diccionario:
        try:
            print(f"ID : {usuario['id']}, Nombre : {usuario['nombre']}, Edad : {usuario['edad']}")
        except:
            print("No hay usuarios en el archivo")

def inicializar_datos():
    ...

def main():
    ...

if __name__ == '__main__':
    main()


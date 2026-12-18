def main():

    persona = {}

    persona["nombre"] = input()
    persona["edad"] = int(input())
    persona["direccion"] = input()
    persona["telefono"] = input()

    print(f"{persona.get('nombre')} tiene {persona.get('edad')} años, vive en {persona.get('direccion')} y su número de teléfono es {persona.get('telefono')}.")
    
if __name__ == "__main__":
    main()
"""
¿Qué ventajas tiene consultar persona["telefono"] frente a mantener una variable distinta para cada dato?
¿Por qué el teléfono debe ser una cadena y no un entero?
Si la persona no proporciona dirección, ¿devolverías None, un texto por defecto o rechazarías la ficha? Explica la decisión.
"""
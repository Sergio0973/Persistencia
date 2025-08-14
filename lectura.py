try:
    with open ("archivo.txt", "r", encoding="utf-8") as archivo:
        contenido = archivo.read()
        print(contenido)
except FileNotFoundError:
    print('Error archivo no encontrado')
    with open ("archivo.txt", "w", encoding="utf-8") as archivo:
        archivo.write("Hola, este es un archivo de prueba. \n")
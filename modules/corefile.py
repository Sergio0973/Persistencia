import os
ARCHIVO_TAREAS = "data/tarea.txt"

def inicializar_archivo():
    if not os.path.exists(ARCHIVO_TAREAS):
        with open (ARCHIVO_TAREAS, "w", encoding="utf-8") as archivo:
            archivo.write("")

#Funciòn para agregar una tarea

def agregar_tarea(tarea):
    with open(ARCHIVO_TAREAS, "a", encoding="utf-8") as archivo:
        archivo.write(f"{tarea}\n")
    print(f" Tarea agregada: {tarea}")

#Funcion para listar todas las tareas

def listar_tareas():
    with open(ARCHIVO_TAREAS,"r",encoding="utf-8") as archivo:
        tareas = archivo.readlines()
    if not tareas:
        print(" No hay tareas registradas.")
    else:
        print("\n Lista de Tareas:")
        for i, tarea in enumerate(tareas, start=1):
            print(f"{i}.{tarea.strip()}")
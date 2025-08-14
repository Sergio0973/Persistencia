#Se importa de otra carpeta o archivo, y se convierte en una libreria
import modules.corefile as cr

if __name__ == "__main__":
    cr.inicializar_archivo()
    tarea = "Crear archico de configuracion | Estado : Pendiente"
    cr.agregar_tarea(tarea)
    cr.listar_tareas()
import json
import os

ARCHIVO = "tareas.json"


def cargar_tareas():
    # Si el archivo existe, se leen las tareas guardadas en sesiones anteriores
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    return []


def guardar_tareas(tareas):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(tareas, archivo, ensure_ascii=False, indent=4)


def mostrar_tareas(tareas, encabezado):
    print(f"=== {encabezado} ===")
    if len(tareas) == 0:
        print("No hay tareas.")
    for i, tarea in enumerate(tareas, 1):
        print(f"{i}. {tarea['titulo']} - {tarea['descripcion']}")


def agregar_tarea(tareas):
    titulo = input("Ingrese el título de la nueva tarea: ")
    descripcion = input("Ingrese la descripción de la tarea: ")
    nueva_tarea = {"titulo": titulo, "descripcion": descripcion, "completada": False}
    tareas.append(nueva_tarea)
    guardar_tareas(tareas)
    print("Tarea agregada con éxito.")


def marcar_completada(tareas):
    pendientes = [tarea for tarea in tareas if not tarea["completada"]]
    mostrar_tareas(pendientes, "Tareas Pendientes")
    if len(pendientes) == 0:
        return
    numero = input("Seleccione el número de tarea a marcar como completada: ")
    if numero.isdigit() and 1 <= int(numero) <= len(pendientes):
        pendientes[int(numero) - 1]["completada"] = True
        guardar_tareas(tareas)
        print("Tarea marcada como completada.")
    else:
        print("Número de tarea no válido.")


def main():
    tareas = cargar_tareas()
    while True:
        print("=== Gestor de Tareas ===")
        print("1. Mostrar tareas pendientes")
        print("2. Mostrar tareas completadas")
        print("3. Agregar nueva tarea")
        print("4. Marcar tarea como completada")
        print("5. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            pendientes = [tarea for tarea in tareas if not tarea["completada"]]
            mostrar_tareas(pendientes, "Tareas Pendientes")
        elif opcion == "2":
            completadas = [tarea for tarea in tareas if tarea["completada"]]
            mostrar_tareas(completadas, "Tareas Completadas")
        elif opcion == "3":
            agregar_tarea(tareas)
        elif opcion == "4":
            marcar_completada(tareas)
        elif opcion == "5":
            guardar_tareas(tareas)
            print("¡Hasta luego! Gracias por usar el Gestor de Tareas.")
            break
        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")


if __name__ == "__main__":
    main()

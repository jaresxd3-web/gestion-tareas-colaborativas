"""Sistema sencillo de gestión de tareas para una práctica de Git."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tareas.json")

def cargar_tareas():
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []

def guardar_tareas(tareas):
    DATA_FILE.write_text(json.dumps(tareas, ensure_ascii=False, indent=2), encoding="utf-8")

def agregar_tarea(tareas, titulo):
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("El título no puede estar vacío.")
    nueva = {"id": max([t["id"] for t in tareas], default=0) + 1,
             "titulo": titulo, "completada": False}
    tareas.append(nueva)
    return nueva

def completar_tarea(tareas, tarea_id):
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            tarea["completada"] = True
            return True
    return False

def eliminar_tarea(tareas, tarea_id):
    for indice, tarea in enumerate(tareas):
        if tarea["id"] == tarea_id:
            del tareas[indice]
            return True
    return False

def mostrar_menu():
    tareas = cargar_tareas()
    while True:
        print("\n=== GESTIÓN DE TAREAS ===")
        print("1. Registrar tarea\n2. Listar tareas\n3. Completar tarea\n4. Eliminar tarea\n5. Salir")
        opcion = input("Selecciona: ").strip()
        if opcion == "1":
            try:
                tarea = agregar_tarea(tareas, input("Título: "))
                guardar_tareas(tareas)
                print(f"Tarea registrada con ID {tarea['id']}.")
            except ValueError as error:
                print(error)
        elif opcion == "2":
            if not tareas:
                print("No hay tareas registradas.")
            for t in tareas:
                estado = "Completada" if t["completada"] else "Pendiente"
                print(f"{t['id']}. {t['titulo']} - {estado}")
        elif opcion == "3":
            try:
                if completar_tarea(tareas, int(input("ID: "))):
                    guardar_tareas(tareas); print("Tarea completada.")
                else: print("No existe ese ID.")
            except ValueError: print("Ingresa un número válido.")
        elif opcion == "4":
            try:
                if eliminar_tarea(tareas, int(input("ID: "))):
                    guardar_tareas(tareas); print("Tarea eliminada.")
                else: print("No existe ese ID.")
            except ValueError: print("Ingresa un número válido.")
        elif opcion == "5":
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    mostrar_menu()

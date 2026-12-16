"""Interfaz de usuario para el recurso todos."""

from negocio import (
    delete_todo,
    get_todo_by_id,
    get_todos,
    post_todo,
    update_todo,
)
from presentación.ayudantes import (
    mostrar_registro,
    mostrar_registros,
    solicitar_entero,
    solicitar_id,
    solicitar_texto,
)


CAMPOS_TAREA = [
    ("id", "ID"),
    ("userId", "ID usuario"),
    ("title", "Tarea"),
    ("completed", "Completada"),
]


def obtener_todos():
    tareas = get_todos()
    if tareas is not None:
        mostrar_registros(tareas, CAMPOS_TAREA, "Tareas")


def obtener_todo_por_id():
    tarea = get_todo_by_id(solicitar_id("tarea"))
    if tarea is not None:
        mostrar_registro(tarea, CAMPOS_TAREA, "Tarea")


def _solicitar_completada():
    while True:
        respuesta = input("¿La tarea está completada? [s/n]: ").strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Responda s para sí o n para no.")


def _solicitar_datos_tarea():
    return {
        "userId": solicitar_entero("ID del usuario: "),
        "title": solicitar_texto("Descripción de la tarea: "),
        "completed": _solicitar_completada(),
    }


def crear_todo():
    post_todo(_solicitar_datos_tarea())


def actualizar_todo():
    todo_id = solicitar_id("tarea")
    update_todo(todo_id, _solicitar_datos_tarea())


def eliminar_todo():
    delete_todo(solicitar_id("tarea"))

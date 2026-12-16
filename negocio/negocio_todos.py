"""Operaciones de negocio para el recurso todos."""

from auxiliares.urls import todos_url
from negocio.operaciones_crud import (
    actualizar,
    crear,
    eliminar,
    obtener_por_id,
    obtener_todos,
)


def get_todos():
    return obtener_todos(todos_url, "tareas")


def get_todo_by_id(todo_id):
    return obtener_por_id(todos_url, "tarea", todo_id)


def post_todo(datos):
    crear(todos_url, "tarea", datos)


def update_todo(todo_id, datos):
    actualizar(todos_url, "tarea", todo_id, datos)


def delete_todo(todo_id):
    eliminar(todos_url, "tarea", todo_id)

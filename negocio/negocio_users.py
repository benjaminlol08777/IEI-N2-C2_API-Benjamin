"""Operaciones de negocio para el recurso users."""

from auxiliares.urls import users_url
from negocio.operaciones_crud import (
    actualizar,
    crear,
    eliminar,
    obtener_por_id,
    obtener_todos,
)


def get_users():
    return obtener_todos(users_url, "usuarios")


def get_user_by_id(user_id):
    return obtener_por_id(users_url, "usuario", user_id)


def post_user(datos):
    crear(users_url, "usuario", datos)


def update_user(user_id, datos):
    actualizar(users_url, "usuario", user_id, datos)


def delete_user(user_id):
    eliminar(users_url, "usuario", user_id)

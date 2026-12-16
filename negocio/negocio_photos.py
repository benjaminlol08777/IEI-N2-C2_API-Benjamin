"""Operaciones de negocio para el recurso photos."""

from auxiliares.urls import photos_url
from negocio.operaciones_crud import (
    actualizar,
    crear,
    eliminar,
    obtener_por_id,
    obtener_todos,
)


def get_photos():
    return obtener_todos(photos_url, "fotos")


def get_photo_by_id(photo_id):
    return obtener_por_id(photos_url, "foto", photo_id)


def post_photo(datos):
    crear(photos_url, "foto", datos)


def update_photo(photo_id, datos):
    actualizar(photos_url, "foto", photo_id, datos)


def delete_photo(photo_id):
    eliminar(photos_url, "foto", photo_id)

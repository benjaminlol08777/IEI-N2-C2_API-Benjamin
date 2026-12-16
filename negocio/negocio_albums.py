"""Operaciones de negocio para el recurso albums."""

from auxiliares.urls import albums_url
from negocio.operaciones_crud import (
    actualizar,
    crear,
    eliminar,
    obtener_por_id,
    obtener_todos,
)


def get_albums():
    return obtener_todos(albums_url, "álbumes")


def get_album_by_id(album_id):
    return obtener_por_id(albums_url, "álbum", album_id)


def post_album(datos):
    crear(albums_url, "álbum", datos)


def update_album(album_id, datos):
    actualizar(albums_url, "álbum", album_id, datos)


def delete_album(album_id):
    eliminar(albums_url, "álbum", album_id)

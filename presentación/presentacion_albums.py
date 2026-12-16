"""Interfaz de usuario para el recurso albums."""

from negocio import (
    delete_album,
    get_album_by_id,
    get_albums,
    post_album,
    update_album,
)
from presentación.ayudantes import (
    mostrar_registro,
    mostrar_registros,
    solicitar_entero,
    solicitar_id,
    solicitar_texto,
)


CAMPOS_ALBUM = [
    ("id", "ID"),
    ("userId", "ID usuario"),
    ("title", "Título"),
]


def obtener_albums():
    albums = get_albums()
    if albums is not None:
        mostrar_registros(albums, CAMPOS_ALBUM, "Álbumes")


def obtener_album_por_id():
    album = get_album_by_id(solicitar_id("álbum"))
    if album is not None:
        mostrar_registro(album, CAMPOS_ALBUM, "Álbum")


def _solicitar_datos_album():
    return {
        "userId": solicitar_entero("ID del usuario: "),
        "title": solicitar_texto("Título del álbum: "),
    }


def crear_album():
    post_album(_solicitar_datos_album())


def actualizar_album():
    album_id = solicitar_id("álbum")
    update_album(album_id, _solicitar_datos_album())


def eliminar_album():
    delete_album(solicitar_id("álbum"))

"""Interfaz de usuario para el recurso photos."""

from negocio import (
    delete_photo,
    get_photo_by_id,
    get_photos,
    post_photo,
    update_photo,
)
from presentación.ayudantes import (
    mostrar_registro,
    mostrar_registros,
    solicitar_entero,
    solicitar_id,
    solicitar_texto,
)


CAMPOS_FOTO = [
    ("id", "ID"),
    ("albumId", "ID álbum"),
    ("title", "Título"),
    ("url", "URL"),
    ("thumbnailUrl", "URL miniatura"),
]


def obtener_photos():
    fotos = get_photos()
    if fotos is not None:
        mostrar_registros(fotos, CAMPOS_FOTO, "Fotos")


def obtener_photo_por_id():
    foto = get_photo_by_id(solicitar_id("foto"))
    if foto is not None:
        mostrar_registro(foto, CAMPOS_FOTO, "Foto")


def _solicitar_datos_photo():
    return {
        "albumId": solicitar_entero("ID del álbum: "),
        "title": solicitar_texto("Título: "),
        "url": solicitar_texto("URL de la foto: "),
        "thumbnailUrl": solicitar_texto("URL de la miniatura: "),
    }


def crear_photo():
    post_photo(_solicitar_datos_photo())


def actualizar_photo():
    photo_id = solicitar_id("foto")
    update_photo(photo_id, _solicitar_datos_photo())


def eliminar_photo():
    delete_photo(solicitar_id("foto"))

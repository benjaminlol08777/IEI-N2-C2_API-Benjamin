"""Interfaz de usuario para el recurso comments."""

from negocio import (
    delete_comment,
    get_comment_by_id,
    get_comments,
    post_comment,
    update_comment,
)
from presentación.ayudantes import (
    mostrar_registro,
    mostrar_registros,
    solicitar_entero,
    solicitar_id,
    solicitar_texto,
)


CAMPOS_COMENTARIO = [
    ("id", "ID"),
    ("postId", "ID publicación"),
    ("name", "Nombre"),
    ("email", "Correo"),
    ("body", "Comentario"),
]


def obtener_comentarios():
    comentarios = get_comments()
    if comentarios is not None:
        mostrar_registros(comentarios, CAMPOS_COMENTARIO, "Comentarios")


def obtener_comentario_por_id():
    comentario = get_comment_by_id(solicitar_id("comentario"))
    if comentario is not None:
        mostrar_registro(comentario, CAMPOS_COMENTARIO, "Comentario")


def _solicitar_datos_comentario():
    return {
        "postId": solicitar_entero("ID de la publicación: "),
        "name": solicitar_texto("Nombre: "),
        "email": solicitar_texto("Correo: "),
        "body": solicitar_texto("Comentario: "),
    }


def crear_comentario():
    post_comment(_solicitar_datos_comentario())


def actualizar_comentario():
    comentario_id = solicitar_id("comentario")
    update_comment(comentario_id, _solicitar_datos_comentario())


def eliminar_comentario():
    delete_comment(solicitar_id("comentario"))

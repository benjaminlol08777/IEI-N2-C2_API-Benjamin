"""Operaciones de negocio para el recurso comments."""

from auxiliares.urls import comments_url
from negocio.operaciones_crud import (
    actualizar,
    crear,
    eliminar,
    obtener_por_id,
    obtener_todos,
)


def get_comments():
    return obtener_todos(comments_url, "comentarios")


def get_comment_by_id(comment_id):
    return obtener_por_id(comments_url, "comentario", comment_id)


def post_comment(datos):
    crear(comments_url, "comentario", datos)


def update_comment(comment_id, datos):
    actualizar(comments_url, "comentario", comment_id, datos)


def delete_comment(comment_id):
    eliminar(comments_url, "comentario", comment_id)

"""Funciones de presentación e interacción con el usuario."""

from presentación.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)

from presentación.presentacion_comments import (
    obtener_comentarios,
    obtener_comentario_por_id,
    crear_comentario,
    actualizar_comentario,
    eliminar_comentario,
)
from presentación.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album,
)
from presentación.presentacion_photos import (
    obtener_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo,
)
from presentación.presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo,
)
from presentación.presentacion_users import (
    obtener_usuarios,
    obtener_usuario_por_id,
    crear_usuario,
    actualizar_usuario,
    eliminar_usuario,
)

from presentación.menu_api import menu_principal
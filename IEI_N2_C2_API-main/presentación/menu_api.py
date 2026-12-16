"""Menús para seleccionar grupos y operaciones de JSONPlaceholder."""

from auxiliares import grupos
from presentación.presentacion_albums import (
    actualizar_album,
    crear_album,
    eliminar_album,
    obtener_album_por_id,
    obtener_albums,
)
from presentación.presentacion_comments import (
    actualizar_comentario,
    crear_comentario,
    eliminar_comentario,
    obtener_comentario_por_id,
    obtener_comentarios,
)
from presentación.presentacion_photos import (
    actualizar_photo,
    crear_photo,
    eliminar_photo,
    obtener_photo_por_id,
    obtener_photos,
)
from presentación.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentación.presentacion_todos import (
    actualizar_todo,
    crear_todo,
    eliminar_todo,
    obtener_todo_por_id,
    obtener_todos,
)
from presentación.presentacion_users import (
    actualizar_usuario,
    crear_usuario,
    eliminar_usuario,
    obtener_usuario_por_id,
    obtener_usuarios,
)


def _menu_recurso(nombre, acciones):
    """Muestra el submenú CRUD de un recurso y ejecuta la opción elegida."""
    while True:
        print(f"\n=== Operaciones de {nombre} ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")


def menu_posts():
    """Muestra las operaciones CRUD de posts."""
    acciones = {
        "1": ("GET (todas)", obtener_posts),
        "2": ("GET por ID", obtener_post_por_id),
        "3": ("POST", crear_post),
        "4": ("PUT", actualizar_post),
        "5": ("DELETE", eliminar_post),
    }
    _menu_recurso("posts", acciones)


def menu_comments():
    """Muestra las operaciones CRUD de comments."""
    acciones = {
        "1": ("GET (todos)", obtener_comentarios),
        "2": ("GET por ID", obtener_comentario_por_id),
        "3": ("POST", crear_comentario),
        "4": ("PUT", actualizar_comentario),
        "5": ("DELETE", eliminar_comentario),
    }
    _menu_recurso("comments", acciones)


def menu_albums():
    """Muestra las operaciones CRUD de albums."""
    acciones = {
        "1": ("GET (todos)", obtener_albums),
        "2": ("GET por ID", obtener_album_por_id),
        "3": ("POST", crear_album),
        "4": ("PUT", actualizar_album),
        "5": ("DELETE", eliminar_album),
    }
    _menu_recurso("albums", acciones)


def menu_photos():
    """Muestra las operaciones CRUD de photos."""
    acciones = {
        "1": ("GET (todas)", obtener_photos),
        "2": ("GET por ID", obtener_photo_por_id),
        "3": ("POST", crear_photo),
        "4": ("PUT", actualizar_photo),
        "5": ("DELETE", eliminar_photo),
    }
    _menu_recurso("photos", acciones)


def menu_todos():
    """Muestra las operaciones CRUD de todos."""
    acciones = {
        "1": ("GET (todas)", obtener_todos),
        "2": ("GET por ID", obtener_todo_por_id),
        "3": ("POST", crear_todo),
        "4": ("PUT", actualizar_todo),
        "5": ("DELETE", eliminar_todo),
    }
    _menu_recurso("todos", acciones)


def menu_users():
    """Muestra las operaciones CRUD de users."""
    acciones = {
        "1": ("GET (todos)", obtener_usuarios),
        "2": ("GET por ID", obtener_usuario_por_id),
        "3": ("POST", crear_usuario),
        "4": ("PUT", actualizar_usuario),
        "5": ("DELETE", eliminar_usuario),
    }
    _menu_recurso("users", acciones)


def menu_principal():
    """Solicita un grupo y abre su menú CRUD."""
    menus = {
        "posts": menu_posts,
        "comments": menu_comments,
        "albums": menu_albums,
        "photos": menu_photos,
        "todos": menu_todos,
        "users": menu_users,
    }

    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")

        print("7. Salir")
        seleccion = input("Seleccione el grupo de datos [1-7]: ").strip()
        if seleccion == "7":
            print("Hasta luego.")
            return
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            menus[grupo]()
            continue

        print("Opción no válida. Intente nuevamente.")
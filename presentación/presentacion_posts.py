"""Interfaz de usuario para las operaciones disponibles sobre posts."""

from negocio import get_posts, get_post_by_id, post_posts, update_post, delete_post
from presentación.ayudantes import crear_tabla, mostrar_registro


CAMPOS_POST = [
    ("id", "ID"),
    ("userId", "ID usuario"),
    ("title", "Título"),
    ("body", "Contenido"),
]


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_post():
    """Solicita un ID de publicación dentro del rango disponible."""
    while True:
        id_post = _solicitar_entero('Ingrese ID de la publicación [1-100]: ')
        if 1 <= id_post <= 100:
            return id_post
        print('El ID de la publicación debe estar entre 1 y 100.')


def _solicitar_id_usuario():
    """Solicita el ID de uno de los usuarios disponibles."""
    while True:
        id_usuario = _solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if 1 <= id_usuario <= 10:
            return id_usuario
        print('El ID de usuario debe estar entre 1 y 10.')


def _solicitar_texto(mensaje):
    """Solicita texto y rechaza una respuesta vacía."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('Este campo no puede quedar vacío.')


def obtener_posts():
    """Consulta las publicaciones en negocio y las muestra en una tabla."""
    tabla_posts = crear_tabla(CAMPOS_POST, "Publicaciones")
    tabla_posts = get_posts(tabla_posts)

    if len(tabla_posts.rows) > 0:
        print(tabla_posts)


def obtener_post_por_id():
    """Solicita un ID y muestra la publicación correspondiente."""
    id_post = _solicitar_id_post()
    post = get_post_by_id(id_post)
    if post is None:
        return

    mostrar_registro(post, CAMPOS_POST, "Publicación")


def crear_post():
    """Solicita los datos requeridos y crea una publicación."""
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Título de la Publicación: ')
    contenido = _solicitar_texto('Contenido de la Publicación: ')
    
    post_posts(id_usuario,titulo,contenido)


def actualizar_post():
    """Solicita los datos de una publicación y actualiza sus campos."""
    id_post = _solicitar_id_post()
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_texto('Nuevo título de la Publicación: ')
    contenido = _solicitar_texto('Nuevo contenido de la Publicación: ')

    update_post(id_post, id_usuario, titulo, contenido)


def eliminar_post():
    """Solicita el ID de una publicación y la elimina."""
    id_post = _solicitar_id_post()
    delete_post(id_post)
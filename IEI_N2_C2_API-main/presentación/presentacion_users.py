"""Interfaz de usuario para el recurso users."""

from negocio import (
    delete_user,
    get_user_by_id,
    get_users,
    post_user,
    update_user,
)
from presentación.ayudantes import (
    mostrar_registro,
    mostrar_registros,
    solicitar_id,
    solicitar_texto,
)


CAMPOS_USUARIO = [
    ("id", "ID"),
    ("name", "Nombre"),
    ("username", "Nombre de usuario"),
    ("email", "Correo"),
    ("address", "Dirección"),
    ("phone", "Teléfono"),
    ("website", "Sitio web"),
    ("company", "Empresa"),
]


def obtener_usuarios():
    usuarios = get_users()
    if usuarios is not None:
        mostrar_registros(usuarios, CAMPOS_USUARIO, "Usuarios")


def obtener_usuario_por_id():
    usuario = get_user_by_id(solicitar_id("usuario"))
    if usuario is not None:
        mostrar_registro(usuario, CAMPOS_USUARIO, "Usuario")


def _solicitar_datos_usuario():
    return {
        "name": solicitar_texto("Nombre completo: "),
        "username": solicitar_texto("Nombre de usuario: "),
        "email": solicitar_texto("Correo: "),
        "address": {
            "street": solicitar_texto("Calle: "),
            "suite": solicitar_texto("Departamento/oficina: "),
            "city": solicitar_texto("Ciudad: "),
            "zipcode": solicitar_texto("Código postal: "),
            "geo": {
                "lat": solicitar_texto("Latitud: "),
                "lng": solicitar_texto("Longitud: "),
            },
        },
        "phone": solicitar_texto("Teléfono: "),
        "website": solicitar_texto("Sitio web: "),
        "company": {
            "name": solicitar_texto("Nombre de la empresa: "),
            "catchPhrase": solicitar_texto("Frase de la empresa: "),
            "bs": solicitar_texto("Área de negocio: "),
        },
    }


def crear_usuario():
    post_user(_solicitar_datos_usuario())


def actualizar_usuario():
    user_id = solicitar_id("usuario")
    update_user(user_id, _solicitar_datos_usuario())


def eliminar_usuario():
    delete_user(solicitar_id("usuario"))

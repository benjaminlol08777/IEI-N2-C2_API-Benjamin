"""Operaciones HTTP compartidas por los recursos de JSONPlaceholder."""

import requests


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP pertenece al rango de éxito 2xx."""
    return 200 <= respuesta.status_code < 300


def _solicitar_json(url, recurso, operacion, metodo, **kwargs):
    """Envía una solicitud y devuelve su JSON cuando la respuesta es exitosa."""
    try:
        respuesta = requests.request(metodo, url, timeout=10, **kwargs)
    except requests.RequestException as error:
        print(f"No se pudo {operacion} {recurso}: {error}")
        return None

    if not _respuesta_exitosa(respuesta):
        print(
            f"No se pudo {operacion} {recurso}. "
            f"HTTP {respuesta.status_code}."
        )
        return None

    if not respuesta.content:
        return []

    try:
        return respuesta.json()
    except ValueError:
        print(f"La API devolvió una respuesta JSON no válida para {recurso}.")
        return None


def obtener_todos(url, recurso):
    """Obtiene todos los elementos de un recurso."""
    resultado = _solicitar_json(url, recurso, "obtener", "GET")
    if resultado is not None and not isinstance(resultado, list):
        print(f"La API devolvió un formato inesperado para {recurso}.")
        return None
    return resultado


def obtener_por_id(url, recurso, identificador):
    """Obtiene un elemento por su ID."""
    resultado = _solicitar_json(
        f"{url}/{identificador}", recurso, "obtener", "GET"
    )
    if resultado == []:
        print(f"La API no devolvió {recurso} con ID {identificador}.")
        return None
    if resultado is not None and not isinstance(resultado, dict):
        print(f"La API devolvió un formato inesperado para {recurso}.")
        return None
    return resultado


def crear(url, recurso, datos):
    """Envía los datos para crear un elemento."""
    resultado = _solicitar_json(url, recurso, "crear", "POST", json=datos)
    if resultado is not None:
        print(f"Creación de {recurso} exitosa:")
        if resultado != []:
            print(resultado)


def actualizar(url, recurso, identificador, datos):
    """Envía los datos para actualizar un elemento."""
    resultado = _solicitar_json(
        f"{url}/{identificador}",
        recurso,
        "actualizar",
        "PUT",
        json=datos,
    )
    if resultado is not None:
        print(f"Actualización de {recurso} exitosa:")
        if resultado != []:
            print(resultado)


def eliminar(url, recurso, identificador):
    """Envía la solicitud para eliminar un elemento."""
    try:
        respuesta = requests.delete(f"{url}/{identificador}", timeout=10)
    except requests.RequestException as error:
        print(f"No se pudo eliminar {recurso}: {error}")
        return

    if _respuesta_exitosa(respuesta):
        print(
            f"Se eliminó el registro de {recurso} "
            f"con ID {identificador}."
        )
    else:
        print(
            f"No se pudo eliminar {recurso} con ID {identificador}. "
            f"HTTP {respuesta.status_code}."
        )

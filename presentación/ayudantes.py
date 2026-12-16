"""Funciones compartidas para solicitar y mostrar datos de los recursos."""

import json

from prettytable import HRuleStyle, PrettyTable, TableStyle


def crear_tabla(campos, titulo=None):
    """Crea una tabla con un formato uniforme y legible en Windows."""
    tabla = PrettyTable()
    tabla.set_style(TableStyle.MSWORD_FRIENDLY)
    tabla.hrules = HRuleStyle.ALL
    tabla.padding_width = 1
    tabla.align = "l"
    tabla.field_names = [etiqueta for _, etiqueta in campos]
    ancho_columna = max(16, min(36, 110 // len(campos)))
    tabla.max_width = {
        etiqueta: max(ancho_columna, len(etiqueta))
        for _, etiqueta in campos
    }

    for etiqueta in tabla.field_names:
        if etiqueta.lower().startswith("id"):
            tabla.align[etiqueta] = "r"

    if titulo:
        tabla.title = titulo
    return tabla


def solicitar_entero(mensaje):
    """Solicita un número entero positivo."""
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero válido.")
            continue
        if valor > 0:
            return valor
        print("El número debe ser mayor que cero.")


def solicitar_texto(mensaje):
    """Solicita texto y rechaza una respuesta vacía."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este campo no puede quedar vacío.")


def solicitar_id(recurso):
    """Solicita el ID del elemento que se va a consultar o modificar."""
    return solicitar_entero(f"Ingrese el ID de {recurso}: ")


def mostrar_registros(registros, campos, titulo="Resultados"):
    """Muestra una lista de diccionarios en una tabla legible."""
    if not registros:
        print("No hay datos para mostrar.")
        return

    tabla = crear_tabla(campos, titulo)
    for registro in registros:
        fila = []
        for campo, _ in campos:
            valor = registro.get(campo, "")
            if isinstance(valor, (dict, list)):
                valor = json.dumps(valor, ensure_ascii=False)
            fila.append(valor)
        tabla.add_row(fila)
    print(tabla)


def mostrar_registro(registro, campos, titulo="Resultado"):
    """Muestra un diccionario individual en una tabla."""
    mostrar_registros([registro], campos, titulo)

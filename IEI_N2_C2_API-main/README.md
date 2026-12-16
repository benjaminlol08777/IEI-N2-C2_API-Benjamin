# Proyecto: API JSONPlaceholder

Este proyecto consume [JSONPlaceholder](https://jsonplaceholder.typicode.com), una API pública de prueba. Permite practicar solicitudes HTTP con distintos grupos de datos.

> **Estado del proyecto:** los seis grupos del menú tienen operaciones CRUD de ejemplo. JSONPlaceholder simula las modificaciones; no las guarda permanentemente.

---

## Ejecutar la aplicación

Se requiere Python y las dependencias listadas en `requirements.txt`. Instálalas en el intérprete que usarás para ejecutar la aplicación:

```bash
python -m pip install -r requirements.txt
```

Iniciar la aplicación desde la carpeta del proyecto:

```bash
python main.py
```

El menú principal permite seleccionar uno de estos grupos:

1. `posts`
2. `comments`
3. `albums`
4. `photos`
5. `todos`
6. `users`
7. Salir

Cada grupo abre un submenú con las opciones para consultar todos los elementos, consultar por ID, crear, actualizar y eliminar. La opción 6 de cada submenú vuelve al menú principal; la opción 7 del menú principal termina la aplicación.

Los resultados se muestran con bordes, títulos y columnas ajustadas; los textos largos se dividen en varias líneas para facilitar la lectura.

<div style="page-break-after: always;"></div>

---

## Ejemplo implementado: `posts`

Al seleccionar `posts`, se muestran las operaciones:

| Opción | Método HTTP | Operación |
| --- | --- | --- |
| 1 | GET | Consulta y muestra todas las publicaciones. |
| 2 | GET | Solicita un ID entre 1 y 100 y muestra esa publicación. |
| 3 | POST | Solicita los datos y crea una publicación de prueba. |
| 4 | PUT | Solicita los datos y actualiza una publicación de prueba. El ID ingresado debe estar entre 1 y 100. |
| 5 | DELETE | Solicita el ID y elimina una publicación de prueba. |
| 6 | — | Sale del submenú. |

El código está organizado así:

| Archivo | Responsabilidad |
| --- | --- |
| `auxiliares/urls.py` | Define las URLs de los recursos de la API. |
| `auxiliares/menus.py` | Define las opciones numéricas del menú principal. |
| `presentación/menu_api.py` | Muestra el menú principal y los submenús CRUD. |
| `presentación/presentacion_posts.py` | Solicita datos al usuario y presenta los resultados. |
| `negocio/negocio_posts.py` | Envía las solicitudes HTTP y procesa sus respuestas. |
| `negocio/operaciones_crud.py` | Comparte las solicitudes HTTP, el control de errores y la validación de respuestas 2xx para los demás recursos. |
| `negocio/negocio_*.py` | Asocia cada recurso con su URL y sus operaciones. |
| `presentación/presentacion_*.py` | Solicita los campos de cada recurso y muestra los resultados. |
| `main.py` | Inicia la aplicación. |

### Datos de una publicación

El recurso `posts` usa estos campos:

```json
{
  "userId": 1,
  "title": "Título de la publicación",
  "body": "Contenido de la publicación"
}
```

Al crear una publicación, JSONPlaceholder devuelve además un `id` de ejemplo. Para obtener una publicación por ID, actualizarla o eliminarla se usa la ruta `/posts/{id}`.

### Respuestas HTTP

Una respuesta se considera exitosa si su código pertenece al rango 2xx:

```python
200 <= respuesta.status_code < 300
```

Por ejemplo, GET y PUT suelen responder `200`, mientras que POST suele responder `201`. JSONPlaceholder es una API de demostración: POST, PUT y DELETE devuelven respuestas de ejemplo, pero los cambios no quedan guardados permanentemente.

<div style="page-break-after: always;"></div>

---

## Campos de cada recurso

Las operaciones GET, POST, PUT y DELETE están disponibles para todos los grupos. Los campos que la aplicación solicita al crear o actualizar son:

| Grupo | URL | Campos principales |
| --- | --- | --- |
| `comments` | [`/comments`](https://jsonplaceholder.typicode.com/comments) | `postId`, `name`, `email`, `body` |
| `albums` | [`/albums`](https://jsonplaceholder.typicode.com/albums) | `userId`, `title` |
| `photos` | [`/photos`](https://jsonplaceholder.typicode.com/photos) | `albumId`, `title`, `url`, `thumbnailUrl` |
| `todos` | [`/todos`](https://jsonplaceholder.typicode.com/todos) | `userId`, `title`, `completed` |
| `users` | [`/users`](https://jsonplaceholder.typicode.com/users) | `name`, `username`, `email`, `address`, `phone`, `website`, `company` |

El `id` lo asigna el servidor al crear el registro; se pide al consultar, actualizar o eliminar. Los ID ingresados deben ser números enteros positivos. En `todos`, `completed` se envía como un valor booleano (`true` o `false`). En `users`, `address` incluye calle, ciudad, código postal y ubicación (`geo`); `company` incluye nombre, frase y área de negocio. La aplicación construye estos objetos anidados antes de enviarlos.

Las operaciones HTTP compartidas están en `negocio/operaciones_crud.py`: por ejemplo, esa capa comprueba si el código de respuesta está entre 200 y 299. Cada archivo `negocio/negocio_*.py` indica qué URL y recurso usar, mientras que los archivos `presentación/presentacion_*.py` contienen las preguntas y los campos propios de cada grupo. Así, cada capa tiene una responsabilidad concreta.

Las respuestas de las operaciones POST, PUT y DELETE son simuladas por JSONPlaceholder: pueden mostrar éxito, pero al volver a consultar no necesariamente verás esos cambios.

<div style="page-break-after: always;"></div>

---

## Lista de revisión

Si desea hacer un checklist para revisar que todo esté funcionando OK, puede usar este ejemplo.

- [x] Los seis grupos se pueden seleccionar desde el menú principal.
- [x] Cada submenú ofrece GET, POST, PUT y DELETE.
- [x] GET muestra los campos propios del recurso.
- [x] GET por ID solicita un ID y muestra solo el objeto correspondiente.
- [x] POST envía un cuerpo JSON con los campos requeridos.
- [x] PUT y DELETE usan el ID del recurso en la URL.
- [x] Los IDs y demás entradas se validan antes de enviar la solicitud.
- [x] Se acepta cualquier respuesta HTTP 2xx como exitosa.
- [x] Los errores de la API se informan claramente.
- [x] Se considera que las modificaciones de JSONPlaceholder son simuladas y no persistentes.

---

# PixelVault — EVA 4 de Programación Back End

PixelVault es una tienda de videojuegos con inventario, cuentas de administrador y cliente, compras e historial de pedidos. En esta evaluación se agregó una API con Django REST Framework para usar esas funciones desde clientes HTTP.

El administrador puede registrar, editar y eliminar videojuegos. El cliente puede comprar y consultar sus pedidos. Las pruebas se realizaron con Postman y Thunder Client.

## Qué se necesita

- Python 3.13. El proyecto se trabajó con Python 3.13.15.
- MariaDB y una conexión local funcionando. La base se trabajó con MariaDB 13.0.2.
- HeidiSQL para importar el respaldo, o un cliente SQL equivalente.
- Las librerías de `requirements.txt`.

El proyecto usa el backend MySQL de Django para conectarse a MariaDB mediante PyMySQL. Las versiones de las librerías corresponden al entorno utilizado para las pruebas.

## Instalación en Windows

Copiar la carpeta completa del proyecto, incluyendo `imagenes`, y abrir una terminal en la carpeta que contiene `manage.py`.

Crear un entorno virtual e instalar las dependencias:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Se usa directamente el Python del entorno para no depender de la activación de PowerShell.

### Base de datos

El respaldo SQL se entrega aparte y no está publicado en este repositorio. En HeidiSQL, abrir `PixelVaultEVA4_Respaldo.sql` con codificación UTF-8 y ejecutar el archivo completo sobre una instalación de prueba. El respaldo crea y selecciona la base `pixelvault_eva4`. No importarlo sobre una base con datos que se quieran conservar: contiene instrucciones para insertar registros.

La conexión se configura con variables de entorno. En la misma terminal de PowerShell donde se ejecutará Django, indicar los datos de MariaDB:

```powershell
$env:DB_NAME = 'pixelvault_eva4'
$env:DB_USER = 'TU_USUARIO_MARIADB'
$env:DB_PASSWORD = 'TU_CONTRASEÑA_MARIADB'
$env:DB_HOST = 'localhost'
$env:DB_PORT = '3306'
```

Las credenciales de MariaDB son distintas de las cuentas de PixelVault. No hay contraseñas de acceso incluidas en el repositorio.

La clave de Django también se puede configurar en `DJANGO_SECRET_KEY`. Para generar una nueva:

```powershell
.\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copiar el resultado y establecerlo en la terminal:

```powershell
$env:DJANGO_SECRET_KEY = 'PEGA_AQUI_TU_CLAVE_GENERADA'
```

Conservar esa clave en la configuración local, fuera del repositorio. Si no se configura, Django genera una clave temporal al iniciar el proceso; los tokens y sesiones anteriores dejan de ser válidos al reiniciarlo.

Si no se utiliza el respaldo, crear una base vacía llamada `pixelvault_eva4`. En ese caso, las migraciones crean las tablas, pero no cargan juegos, usuarios ni compras.

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py runserver
```

Con el servidor iniciado, abrir `http://127.0.0.1:8000/`. Para detenerlo, usar Ctrl + C.

Si hace falta un administrador nuevo:

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

Los clientes se crean desde `/registro/`. Las cuentas del respaldo conservan sus contraseñas; no se incluyen contraseñas en este documento.

### Imágenes

La base guarda la ruta de cada portada y el archivo se guarda en `imagenes/portadas/`. Por eso el SQL y la carpeta de imágenes deben copiarse juntos. Importar solo el SQL no recupera las imágenes.

## Cómo está organizado

| Archivo o carpeta | Uso |
|---|---|
| `manage.py` | Ejecutar los comandos de Django. |
| `PixelVault/settings.py` | Configuración, conexión a la base y autenticación. |
| `PixelVault/urls.py` | Rutas principales y obtención de tokens. |
| `inventario/models.py` | Modelos Videojuego, Pedido y DetallePedido. |
| `inventario/serializers.py` | Conversión a JSON y validación de datos. |
| `inventario/api_views.py` | Consultas, CRUD y compras mediante la API. |
| `inventario/views.py` | Funciones de la página web. |
| `inventario/urls.py` | Rutas del inventario y de la API. |
| `templates/` y `static/` | Páginas HTML y estilos. |
| `imagenes/` | Archivos subidos como portadas. |
| `Evidencias_EVA4/` | Capturas de las pruebas y su índice. |

## Autenticación JWT

Enviar `POST /api/token/` con Body → raw → JSON:

```json
{
    "username": "TU_USUARIO_PIXELVAULT",
    "password": "TU_CONTRASEÑA_PIXELVAULT"
}
```

La respuesta entrega `access` y `refresh`. En una solicitud protegida, usar Authorization → Bearer Token y pegar solo el valor de `access`, sin comillas. El encabezado que se envía es:

```text
Authorization: Bearer VALOR_DEL_ACCESS
```

Si el acceso vence, enviar `POST /api/token/refresh/` con:

```json
{
    "refresh": "VALOR_DEL_REFRESH"
}
```

Esto entrega otro `access` para la misma cuenta. Renovar el token no cambia los permisos del usuario.

## Rutas de la API

Dirección base: `http://127.0.0.1:8000`. Todas las rutas llevan la barra final `/`.

| Método | Ruta | Acceso | Resultado correcto |
|---|---|---|---|
| POST | `/api/token/` | Usuario y contraseña en JSON | 200, tokens JWT. |
| POST | `/api/token/refresh/` | Token refresh en JSON | 200, nuevo access. |
| GET | `/api/videojuegos/` | Público, sin token | 200, catálogo. |
| GET | `/api/videojuegos/<id>/` | Público, sin token | 200, un videojuego. |
| POST | `/api/videojuegos/crear/` | Administrador (`is_staff=True`) | 201, videojuego creado. |
| PATCH | `/api/videojuegos/<id>/editar/` | Administrador | 200, videojuego actualizado. |
| DELETE | `/api/videojuegos/<id>/eliminar/` | Administrador | 204, sin cuerpo de respuesta. |
| POST | `/api/videojuegos/<id>/comprar/` | Cliente autenticado (`is_staff=False`) | 201, pedido registrado. |
| GET | `/api/mis-compras/` | Usuario autenticado | 200, pedidos de esa cuenta. |
| GET | `/api/compras/<id>/` | Dueño del pedido | 200, comprobante y detalles. |

La edición está implementada con PATCH. No hay una ruta de actualización mediante PUT. En la API, el historial filtra por el usuario autenticado; el comprobante también exige ser dueño del pedido, incluso si quien consulta es administrador.

### Crear o cambiar una portada

Para crear un videojuego, enviar POST a `/api/videojuegos/crear/` con Body → form-data:

| Campo | Tipo | Ejemplo |
|---|---|---|
| titulo | Text | Juego de prueba |
| plataforma | Text | PC |
| genero | Text | Aventura |
| precio | Text | 19990 |
| stock | Text | 5 |
| portada | File | Seleccionar una imagen válida. |

Postman y Thunder Client preparan el encabezado multipart al seleccionar form-data. No escribir manualmente ese Content-Type.

Para cambiar solo la portada, enviar PATCH a la ruta de edición con una fila `portada` de tipo File. Para editar solo el stock, usar Body → JSON:

```json
{
    "stock": 8
}
```

PATCH conserva los campos que no se envían. El stock no admite valores negativos.

### Comprar

Con el token de un cliente, enviar POST a `/api/videojuegos/<id>/comprar/`:

```json
{
    "cantidad": 1
}
```

La cantidad debe ser un entero mayor o igual a 1. El precio se obtiene del videojuego en la base de datos. Si alcanza el stock, se crea el pedido y su detalle, y se descuentan las unidades. Estas operaciones se realizan dentro de una transacción y se bloquea el videojuego mientras se procesa la compra.

Cada POST exitoso registra una compra nueva. Si se rechaza por falta de stock, no se registra el pedido ni se descuentan unidades.

## Respuestas y pruebas

| Código | Ejemplo probado |
|---|---|
| 200 | Consulta del catálogo, edición, historial o comprobante propio. |
| 201 | Creación de videojuego o compra. |
| 204 | Eliminación de un videojuego sin compras. La respuesta viene vacía. |
| 400 | Stock negativo o compra con más unidades que las disponibles. |
| 401 | Solicitud protegida sin token, token vencido o credenciales incorrectas. |
| 403 | Cliente que intenta editar el inventario. También se impide comprar como administrador. |
| 404 | ID inexistente o comprobante que pertenece a otra cuenta. |
| 405 | Método no permitido, por ejemplo GET en la ruta de creación. |
| 409 | Intento de eliminar un videojuego con compras registradas. |
| 415 | Envío de texto plano cuando se esperaba JSON. |

Las capturas numeradas están en `Evidencias_EVA4/`; su índice explica cada prueba. Incluyen el CRUD, imágenes, permisos, compra y comprobante en Postman, además de consulta y edición en Thunder Client. No todas las respuestas de esta tabla tienen una captura propia.

Los ID de las capturas corresponden a esa ejecución. El videojuego de prueba 28 se creó y luego se eliminó. Halo tiene ID 7; durante las pruebas bajó de 3 a 2 unidades por una compra y después se actualizó a 5 desde Thunder Client. Eso explica los distintos valores de stock entre capturas.

## Respaldo y entrega

Para conservar el trabajo, guardar la carpeta completa y un SQL actualizado de `pixelvault_eva4`. El SQL representa los datos del momento de la exportación: un respaldo anterior a las pruebas no incluye los pedidos o cambios posteriores.

Antes de entregar, ocultar contraseñas y tokens en las capturas y comprobar que el SQL sea el último exportado. La carpeta del pendrive es una copia local; la publicación del repositorio se hace aparte.

El proyecto está preparado para uso local de clases. Antes de publicarlo en Internet hay que configurar secretos, credenciales, hosts y desactivar DEBUG.

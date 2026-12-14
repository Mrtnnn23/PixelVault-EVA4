# Pruebas de PixelVault — EVA 4

Las capturas se tomaron en Postman y Thunder Client. En cada prueba se puede ver la ruta, el método HTTP y la respuesta del servidor.

## Postman

| N.º | Captura | Qué muestra |
|---|---|---|
| 01 | [Catálogo](01_listar_videojuegos_postman.png) | GET del catálogo con respuesta 200 y videojuegos en JSON. |
| 02 | [Detalle](02_detalle_videojuego_postman.png) | Consulta del videojuego 4 por su ID, con respuesta 200. |
| 03 | [ID inexistente](03_videojuego_inexistente_404.png) | El ID 999999 devuelve 404. |
| 04 | Inicio de sesión (pendiente de incorporar) | La captura original muestra la contraseña y los tokens. Se dejó fuera de esta carpeta. Incorporar una copia con esos valores ocultos y conservar visibles la ruta, el código 200 y los nombres access y refresh. |
| 05 | [Crear videojuego](05_crear_videojuego_201.png) | Creación del juego de prueba 28 con portada, respuesta 201. |
| 06 | [Editar stock](06_editar_stock_200.png) | PATCH cambia el stock del juego 28 a 8, respuesta 200. |
| 07 | [Cambiar portada](07_actualizar_portada_200.png) | PATCH cambia la imagen del juego 28 a gta6x.jpg y conserva el stock. |
| 08 | [Stock negativo](08_stock_negativo_400.png) | El valor -1 se rechaza con 400 y un mensaje de validación. |
| 09 | [Sin autenticación](09_edicion_sin_token_401.png) | Edición sin credenciales, respuesta 401. |
| 10 | [Permisos del cliente](10_edicion_cliente_403.png) | Cliente identificado que intenta editar el inventario, respuesta 403. |
| 11 | [Eliminar](11_eliminar_videojuego_204.png) | DELETE del juego 28 con respuesta 204 sin contenido. |
| 12 | [Comprobar eliminación](12_verificar_eliminacion_404.png) | El juego eliminado ya no se encuentra, respuesta 404. |
| 13 | [Stock antes de comprar](13_stock_antes_compra.png) | Cantidad disponible de Halo antes de registrar la compra. |
| 14 | [Compra](14_compra_exitosa_201.png) | Compra de una unidad de Halo; se crea el pedido 7 por 35990.000. |
| 15 | [Stock después de comprar](15_stock_despues_compra.png) | Halo queda con 2 unidades después de la compra. |
| 16 | [Historial](16_historial_compras_200.png) | La cuenta cliente consulta sus pedidos 7 y 6. |
| 17 | [Comprobante](17_comprobante_compra_200.png) | Pedido 7 con título, cantidad, precio unitario y subtotal. |
| 18 | [Comprobante de otra cuenta](18_comprobante_otra_cuenta_404.png) | La consulta con una cuenta que no es dueña recibe 404. |
| 19 | [Stock insuficiente](19_compra_stock_insuficiente_400.png) | Compra de 3 unidades cuando quedan 2, rechazada con 400. |

## Thunder Client

| N.º | Captura | Qué muestra |
|---|---|---|
| 20 | [Consulta del catálogo](20_thunder_consulta_200.png) | Consulta GET desde el segundo cliente HTTP, con respuesta 200. |
| 21 | [Edición autenticada](21_thunder_edicion_200.png) | PATCH con JWT que cambia el stock de Halo a 5, respuesta 200. |

## Lectura de los resultados

El stock de Halo cambia durante las pruebas: primero se compra una unidad y después el administrador lo actualiza desde Thunder Client. Las capturas corresponden a esos momentos distintos. El juego 28 se usa para demostrar el CRUD y se elimina al terminar esa parte.

Estas evidencias no muestran una prueba de carga ni de compras simultáneas. La revisión del respaldo del pendrive tampoco fue una restauración de prueba del SQL.

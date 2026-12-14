from django.contrib import admin
from .models import Videojuego, Pedido, DetallePedido

admin.site.register(Videojuego)
admin.site.register(Pedido)
admin.site.register(DetallePedido)

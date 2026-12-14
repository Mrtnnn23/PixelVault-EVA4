from django.urls import path
from . import views
from . import api_views

urlpatterns = [
    path('', views.inicio, name = 'inicio'),
    path('inventario/', views.inventario, name = 'inventario'),
    path('crear/', views.crear, name = 'crear'),
    path('editar/<int:id>/', views.editar, name = 'editar'),
    path('eliminar/<int:id>/', views.eliminar, name = 'eliminar'),
    path('registro/', views.registro, name='registro'),
    path('comprar/<int:id>/', views.comprar, name='comprar'),
    path('comprobante/<int:id>/', views.comprobante, name='comprobante'),
    path('mis-compras/', views.mis_compras, name='mis_compras'),
    path('api/videojuegos/', api_views.listar_videojuegos, name='api_videojuegos'),
    path('api/videojuegos/<int:id>/', api_views.detalle_videojuego, name='api_videojuego_detalle'),
    path('api/videojuegos/crear/',api_views.crear_videojuego,name='api_videojuego_crear',),
    path('api/videojuegos/<int:id>/editar/',api_views.editar_videojuego,name='api_videojuego_editar',),
    path('api/videojuegos/<int:id>/eliminar/',api_views.eliminar_videojuego,name='api_videojuego_eliminar',),
    path('api/mis-compras/',api_views.mis_compras,name='api_mis_compras',),
    path('api/videojuegos/<int:id>/comprar/',api_views.comprar_videojuego,name='api_videojuego_comprar',),
    path('api/compras/<int:id>/',api_views.comprobante,name='api_comprobante',),
]


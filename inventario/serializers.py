from rest_framework import serializers
from .models import Videojuego, Pedido
from .models import Videojuego, Pedido, DetallePedido

class VideojuegoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Videojuego
        fields = [
            'id',
            'titulo',
            'plataforma',
            'genero',
            'precio',
            'stock',
            'portada',
        ]

class PedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pedido
        fields = ['id', 'fecha', 'total']

class CompraSerializer(serializers.Serializer):
    cantidad = serializers.IntegerField(min_value=1)

class DetallePedidoSerializer(serializers.ModelSerializer):
    titulo = serializers.CharField(
        source='videojuego.titulo',
        read_only=True,
    )

    class Meta:
        model = DetallePedido
        fields = [
            'videojuego', 'titulo', 'cantidad',
            'precioUnitario', 'subtotal',
        ]

class ComprobanteSerializer(serializers.ModelSerializer):
    detalles = DetallePedidoSerializer(
        source='detallepedido_set',
        many=True,
        read_only=True,
    )

    class Meta:
        model = Pedido
        fields = ['id', 'fecha', 'total', 'detalles']
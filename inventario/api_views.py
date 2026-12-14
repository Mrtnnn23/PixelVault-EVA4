from django.db import transaction
from django.db.models.deletion import ProtectedError
from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response

from .models import Videojuego, Pedido, DetallePedido
from .serializers import VideojuegoSerializer, PedidoSerializer, CompraSerializer, ComprobanteSerializer


@api_view(['GET'])
def listar_videojuegos(request):
    videojuegos = Videojuego.objects.all()
    serializer = VideojuegoSerializer(
        videojuegos,
        many=True,
        context={'request': request},
    )
    return Response(serializer.data)

@api_view(['GET'])
def detalle_videojuego(request, id):
    videojuego = get_object_or_404(Videojuego, id=id)
    serializer = VideojuegoSerializer(
        videojuego,
        context={'request': request},
    )
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAdminUser])
def crear_videojuego(request):
    serializer = VideojuegoSerializer(
        data=request.data,
        context={'request': request},
    )
    serializer.is_valid(raise_exception=True)
    serializer.save()

    return Response(
        serializer.data,
        status=status.HTTP_201_CREATED,
    )

@api_view(['PATCH'])
@permission_classes([IsAdminUser])
def editar_videojuego(request, id):
    videojuego = get_object_or_404(Videojuego, id=id)
    serializer = VideojuegoSerializer(
        videojuego,
        data=request.data,
        partial=True,
        context={'request': request},
    )
    serializer.is_valid(raise_exception=True)
    serializer.save()

    return Response(serializer.data)

@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def eliminar_videojuego(request, id):
    videojuego = get_object_or_404(Videojuego, id=id)

    try:
        videojuego.delete()
    except ProtectedError:
        return Response(
            {'detail': 'No se puede eliminar porque tiene compras registradas.'},
            status=status.HTTP_409_CONFLICT,
        )

    return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def mis_compras(request):
    pedidos = Pedido.objects.filter(
        cliente=request.user
    ).order_by('-fecha')

    serializer = PedidoSerializer(pedidos, many=True)
    return Response(serializer.data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def comprar_videojuego(request, id):
    if request.user.is_staff:
        return Response(
            {'detail': 'Solo los clientes pueden realizar compras.'},
            status=status.HTTP_403_FORBIDDEN,
        )

    serializer = CompraSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    cantidad = serializer.validated_data['cantidad']

    with transaction.atomic():
        videojuego = get_object_or_404(
            Videojuego.objects.select_for_update(),
            id=id,
        )

        if cantidad > videojuego.stock:
            return Response(
                {'detail': 'No hay suficientes unidades disponibles.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        total = videojuego.precio * cantidad

        pedido = Pedido.objects.create(
            cliente=request.user,
            total=total,
        )

        DetallePedido.objects.create(
            pedido=pedido,
            videojuego=videojuego,
            cantidad=cantidad,
            precioUnitario=videojuego.precio,
            subtotal=total,
        )

        videojuego.stock -= cantidad
        videojuego.save(update_fields=['stock'])

    return Response(
        PedidoSerializer(pedido).data,
        status=status.HTTP_201_CREATED,
    )

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def comprobante(request, id):
    pedido = get_object_or_404(
        Pedido,
        id=id,
        cliente=request.user,
    )

    serializer = ComprobanteSerializer(pedido)
    return Response(serializer.data)
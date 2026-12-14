from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.db import transaction
from django.db.models.deletion import ProtectedError
from .models import Videojuego, Pedido, DetallePedido
from .forms import VideojuegoForm, RegistroForm, CompraForm



def inicio(request):
    videojuegos = Videojuego.objects.all()

    unidades = 0
    stockBajo = []
    plataformas = []

    for videojuego in videojuegos:
        unidades += videojuego.stock

        if videojuego.stock < 5:
            stockBajo.append(videojuego)

        if videojuego.plataforma not in plataformas:
            plataformas.append(videojuego.plataforma)

    datos = {
        'cantidadJuegos': len(videojuegos),
        'unidades': unidades,
        'cantidadBajo': len(stockBajo),
        'cantidadPlataformas': len(plataformas),
        'stockBajo': stockBajo[:3],
        'catalogo': videojuegos[:4]
    }

    return render(request, 'paginas/inicio.html', datos)



def inventario(request):
    videojuegos = Videojuego.objects.all()

    unidades = 0
    stockBajo = 0
    plataformas = []
    generos = []

    for videojuego in videojuegos:
        unidades += videojuego.stock

        if videojuego.stock < 5:
            stockBajo += 1

        if videojuego.plataforma not in plataformas:
            plataformas.append(videojuego.plataforma)

        if videojuego.genero not in generos:
            generos.append(videojuego.genero)

    datos = {
        'videojuegos': videojuegos,
        'cantidadJuegos': len(videojuegos),
        'unidades': unidades,
        'cantidadPlataformas': len(plataformas),
        'cantidadBajo': stockBajo,
        'plataformas': plataformas,
        'generos': generos
    }

    return render(request, 'videojuegos/index.html', datos)



@login_required
def crear(request):

    if not request.user.is_staff:
        return HttpResponseForbidden(
            "No tienes permisos para agregar videojuegos."
        )

    formulario = VideojuegoForm(
        request.POST or None,
        request.FILES or None
    )

    if formulario.is_valid():
        formulario.save()
        return redirect('inventario')

    return render(
        request,
        'videojuegos/crear.html',
        {'formulario': formulario}
    )


@login_required
def editar(request, id):

    if not request.user.is_staff:
        return HttpResponseForbidden(
            "No tienes permisos para editar videojuegos."
        )

    videojuego = get_object_or_404(Videojuego, id=id)

    formulario = VideojuegoForm(
        request.POST or None,
        request.FILES or None,
        instance=videojuego
    )

    if formulario.is_valid() and request.POST:
        formulario.save()
        return redirect('inventario')

    return render(
        request,
        'videojuegos/editar.html',
        {'formulario': formulario}
    )



@login_required
def eliminar(request, id):

    if not request.user.is_staff:
        return HttpResponseForbidden(
            "No tienes permisos para eliminar videojuegos."
        )

    if request.method == 'POST':

        videojuego = get_object_or_404(Videojuego, id=id)

        portada = videojuego.portada

        try:
            videojuego.delete()
        except ProtectedError:
            messages.warning(
                request,
                'No se puede eliminar este videojuego porque tiene compras registradas.'
            )
            return redirect('inventario')

        if portada:
            portada.delete(save=False)

    return redirect('inventario')


def registro(request):

    formulario = RegistroForm(request.POST or None)

    if formulario.is_valid():
        formulario.save()
        return redirect('login')

    return render(
        request,
        'registration/registro.html',
        {'formulario': formulario}
    )


@login_required
def comprar(request, id):

    if request.user.is_staff:
        return HttpResponseForbidden(
            "Solo los clientes pueden realizar compras."
        )

    videojuego = get_object_or_404(Videojuego, id=id)

    formulario = CompraForm(request.POST or None)

    if request.method == 'POST' and formulario.is_valid():

        cantidad = formulario.cleaned_data['cantidad']

        with transaction.atomic():

            videojuego = Videojuego.objects.select_for_update().get(id=id)

            if cantidad > videojuego.stock:

                formulario.add_error(
                    'cantidad',
                    'No hay suficientes unidades disponibles.'
                )

            else:

                subtotal = videojuego.precio * cantidad

                pedido = Pedido.objects.create(
                    cliente=request.user,
                    total=subtotal
                )

                DetallePedido.objects.create(
                    pedido=pedido,
                    videojuego=videojuego,
                    cantidad=cantidad,
                    precioUnitario=videojuego.precio,
                    subtotal=subtotal
                )

                videojuego.stock -= cantidad
                videojuego.save()

                return redirect(
                    'comprobante',
                    id=pedido.id
                )

    datos = {
        'videojuego': videojuego,
        'formulario': formulario
    }

    return render(
        request,
        'videojuegos/comprar.html',
        datos
    )


@login_required
def comprobante(request, id):

    pedido = get_object_or_404(
        Pedido,
        id=id,
        cliente=request.user
    )

    detalles = DetallePedido.objects.filter(
        pedido=pedido
    )

    datos = {
        'pedido': pedido,
        'detalles': detalles
    }

    return render(
        request,
        'videojuegos/comprobante.html',
        datos
    )


@login_required
def mis_compras(request):

    if request.user.is_staff:
        return HttpResponseForbidden(
            "Solo los clientes pueden consultar sus compras."
        )

    pedidos = Pedido.objects.filter(
        cliente=request.user
    ).order_by('-fecha')

    datos = {
        'pedidos': pedidos
    }

    return render(
        request,
        'videojuegos/misCompras.html',
        datos
    )

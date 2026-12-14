from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Videojuego(models.Model):
    titulo = models.CharField(max_length=100)
    plataforma = models.CharField(max_length=50)
    genero = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=3)
    stock = models.PositiveIntegerField(default=0)
    portada = models.ImageField(upload_to= 'portadas/')

    def __str__(self):
        return self.titulo

class Pedido(models.Model):
    cliente = models.ForeignKey(User, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=12, decimal_places=3, default=0)

    def __str__(self):
        return "Pedido " + str(self.id)


class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    videojuego = models.ForeignKey(Videojuego, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField()
    precioUnitario = models.DecimalField(max_digits=10, decimal_places=3)
    subtotal = models.DecimalField(max_digits=12, decimal_places=3)

    def __str__(self):
        return self.videojuego.titulo

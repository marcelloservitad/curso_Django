from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Categoria(models.Model):
    nombre= models.CharField(max_length=25)

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre= models.CharField(max_length=40)
    precio= models.IntegerField()
    stock= models.IntegerField(default=0)
    categoria= models.ForeignKey(Categoria, on_delete=models.CASCADE)
    imagen=models.ImageField(upload_to='productos/', null= True, blank=True)

    def __str__(self):
        return f"{self.nombre} (${self.precio})"

class MovimientoStock(models.Model):
    TIPO_CHOICES = [
        ('ENTRADA', 'Entrada de stock'),
        ('SALIDA','Salida de stock'),

    ]

    producto= models.ForeignKey(Producto, on_delete=models.CASCADE)
    tipo= models.CharField(max_length=10, choices=TIPO_CHOICES)
    cantidad= models.PositiveIntegerField()
    fecha=models.DateTimeField(auto_now_add=True)
    usuario=models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    observacion= models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.tipo} - {self.producto.nombre} x {self.cantidad}"
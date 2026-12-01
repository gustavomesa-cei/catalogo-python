import uuid
from django.db import models


class Autor(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    nombre = models.CharField(max_length=150)

    def __str__(self):
        return self.nombre


class Categoria(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre


class Libro(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    titulo = models.CharField(max_length=200)
    anio = models.IntegerField(verbose_name="Año de publicación")

    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    categorias = models.ManyToManyField(Categoria)

    @property
    def antiguedad(self):
        from datetime import datetime
        return datetime.now().year - self.anio

    def __str__(self):
        return f"{self.titulo} ({self.anio})"

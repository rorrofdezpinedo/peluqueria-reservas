from django.db import models

class Peluquero(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    activo = models.BooleanField(default=True)
    def __str__(self):
        return self.nombre + ("" if self.activo else " (inactivo)")

class Cita(models.Model):
    cliente = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    telefono = models.CharField(max_length=20, blank=True)
    fecha = models.DateTimeField()
    peluquero = models.ForeignKey(Peluquero, on_delete=models.PROTECT, null=True, blank=True, related_name="citas")
    notas = models.TextField(blank=True)
    class Meta:
        ordering = ["fecha"]
    def __str__(self):
        return f"{self.cliente} — {self.fecha:%Y-%m-%d %H:%M}"

from django.contrib import admin
from .models import Cita, Peluquero

@admin.register(Peluquero)
class PeluqueroAdmin(admin.ModelAdmin):
    list_display = ("nombre", "activo")
    list_filter = ("activo",)
    search_fields = ("nombre",)

@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):
    list_display = ("cliente", "fecha", "peluquero")
    list_filter = ("fecha", "peluquero")
    search_fields = ("cliente", "peluquero__nombre")
    readonly_fields = ("cliente", "email", "telefono", "fecha", "peluquero", "notas")
    def has_add_permission(self, request):
        return False
    def has_delete_permission(self, request, obj=None):
        return False

from django import forms
from .models import Cita, Peluquero

class CitaForm(forms.ModelForm):
    fecha = forms.DateTimeField(widget=forms.DateTimeInput(attrs={"type": "datetime-local"}))
    peluquero = forms.ModelChoiceField(queryset=Peluquero.objects.filter(activo=True), required=True)
    class Meta:
        model = Cita
        fields = ["cliente", "email", "telefono", "fecha", "peluquero", "notas"]

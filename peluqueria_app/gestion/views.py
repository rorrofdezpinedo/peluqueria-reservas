from django.shortcuts import render, redirect
from .models import Cita
from .forms import CitaForm

def home(request):
    return render(request, "gestion/home.html")

def lista_citas(request):
    citas = Cita.objects.all()
    return render(request, "gestion/lista_citas.html", {"citas": citas})

def reservar_cita(request):
    if request.method == "POST":
        form = CitaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("gracias")
    else:
        form = CitaForm()
    return render(request, "gestion/reservar.html", {"form": form})

def gracias(request):
    return render(request, "gestion/gracias.html")

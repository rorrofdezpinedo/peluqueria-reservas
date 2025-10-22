from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("citas/", views.lista_citas, name="lista_citas"),
    path("reservar/", views.reservar_cita, name="reservar"),
    path("gracias/", views.gracias, name="gracias"),
]

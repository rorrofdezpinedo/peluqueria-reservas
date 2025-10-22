from django.contrib import admin
from django.urls import path, include
urlpatterns = [
    path("", include("peluqueria_app.gestion.urls")),
    path("admin/", admin.site.urls),
    path("gestion/", include("peluqueria_app.gestion.urls")),
]

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("cantantes/", include("apps.cantante.urls")),
    path("canciones/", include("apps.cancion.urls")),
]

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Incluye con namespace usando la tupla (module, app_name)
    path('', include(('mascotas.urls', 'mascotas'), namespace='mascotas')),
]

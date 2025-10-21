from django.contrib import admin
from .models import Mascota 

admin.site.register(Mascota)

from .models import Cliente, Solicitud

admin.site.register(Cliente)
admin.site.register(Solicitud)

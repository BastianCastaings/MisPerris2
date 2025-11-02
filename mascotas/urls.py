from django.urls import path
from . import views

app_name = 'mascotas'

urlpatterns = [
    # Públicas
    path('', views.index, name='index'),
    path('galeria/', views.galeria, name='galeria'),
    path('formulario/', views.formulario, name='formulario'),
    path('quienes-somos/', views.quienes_somos, name='quienes_somos'),

    # Auth / panel
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('cambiar-estado/<int:id>/', views.cambiar_estado_solicitud, name='cambiar_estado_solicitud'),

    # CRUD Mascotas
    path('mascotas/', views.lista_mascotas, name='lista_mascotas'),
    path('mascotas/agregar/', views.agregar_mascota, name='agregar_mascota'),
    path('mascotas/editar/<int:id>/', views.editar_mascota, name='editar_mascota'),
    path('mascotas/eliminar/<int:id>/', views.eliminar_mascota, name='eliminar_mascota'),

    # CRUD Clientes
    path('clientes/', views.lista_clientes, name='lista_clientes'),
    path('clientes/agregar/', views.agregar_cliente, name='agregar_cliente'),
    path('clientes/editar/<int:id>/', views.editar_cliente, name='editar_cliente'),
    path('clientes/eliminar/<int:id>/', views.eliminar_cliente, name='eliminar_cliente'),

    # CRUD Solicitudes
    path('solicitudes/', views.lista_solicitudes, name='lista_solicitudes'),
    path('solicitudes/agregar/', views.agregar_solicitud, name='agregar_solicitud'),
    path('solicitudes/editar/<int:id>/', views.editar_solicitud, name='editar_solicitud'),
    path('solicitudes/eliminar/<int:id>/', views.eliminar_solicitud, name='eliminar_solicitud'),
    path('solicitudes/buscar/', views.buscar_solicitud_por_rut, name='buscar_solicitud_por_rut'),
]

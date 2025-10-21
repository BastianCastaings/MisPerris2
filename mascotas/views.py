from django.shortcuts import render, redirect, get_object_or_404
from .models import Mascota, Cliente, Solicitud
from .forms import MascotaForm, ClienteForm, SolicitudForm
from django.contrib import messages
from django.db import IntegrityError

def index(request):
    return render(request, "mascotas/index.html")

def galeria(request):
    perros = [
        {"nombre": "Lulo", "imagen": "images/perro1.jpg"},
        {"nombre": "Perruno", "imagen": "images/perro2.jpg"},
        {"nombre": "Lilo", "imagen": "images/perro3.jpg"},
        {"nombre": "Tuno", "imagen": "images/perro4.jpg"},
    ]
    return render(request, "mascotas/galeria.html", {"perros": perros})

def formulario(request):
    """Formulario de adopción para clientes logueados"""
    cliente_id = request.session.get('cliente_id')
    if not cliente_id:
        messages.error(request, 'Debes iniciar sesión para enviar una solicitud.')
        return redirect('mascotas:login')

    cliente = get_object_or_404(Cliente, id=cliente_id)

    if request.method == 'POST':
        form = SolicitudForm(request.POST)
        if form.is_valid():
            solicitud = form.save(commit=False)
            solicitud.cliente = cliente  # asigna el cliente automáticamente
            solicitud.save()
            messages.success(request, 'Tu solicitud ha sido enviada correctamente.')
            return redirect('mascotas:index')
        else:
            messages.error(request, 'Por favor corrige los errores del formulario.')
    else:
        form = SolicitudForm()

    return render(request, 'mascotas/form.html', {'form': form, 'titulo': 'Solicitud de Adopción'})


def quienes_somos(request):
    return render(request, "mascotas/quienes_somos.html")

# --- CRUD MASCOTAS ---
def lista_mascotas(request):
    mascotas = Mascota.objects.all()
    return render(request, 'mascotas/lista.html', {'mascotas': mascotas})

def agregar_mascota(request):
    if request.method == 'POST':
        form = MascotaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('mascotas:lista_mascotas')
    else:
        form = MascotaForm()
    return render(request, 'mascotas/agregar_mascota.html', {'form': form, 'titulo': 'Agregar Mascota'})

def editar_mascota(request, id):
    mascota = get_object_or_404(Mascota, id=id)
    if request.method == 'POST':
        form = MascotaForm(request.POST, instance=mascota)
        if form.is_valid():
            form.save()
            return redirect('mascotas:lista_mascotas')
    else:
        form = MascotaForm(instance=mascota)
    return render(request, 'mascotas/form.html', {'form': form, 'titulo': 'Editar Mascota'})

def eliminar_mascota(request, id):
    mascota = get_object_or_404(Mascota, id=id)
    mascota.delete()
    return redirect('mascotas:lista_mascotas')

# --- CRUD CLIENTES ---
def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'clientes/lista.html', {'clientes': clientes})

def agregar_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('mascotas:lista_clientes')
    else:
        form = ClienteForm()
    return render(request, 'clientes/form.html', {'form': form, 'titulo': 'Agregar Cliente'})

def editar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect('mascotas:lista_clientes')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'clientes/form.html', {'form': form, 'titulo': 'Editar Cliente'})

def eliminar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    cliente.delete()
    return redirect('mascotas:lista_clientes')

# --- CRUD SOLICITUDES ---
def lista_solicitudes(request):
    # Solo el admin puede ver la lista de solicitudes
    if 'is_admin' not in request.session:
        return redirect('mascotas:login')

    solicitudes = Solicitud.objects.select_related('cliente', 'mascota').all()
    return render(request, 'solicitudes/lista.html', {'solicitudes': solicitudes})


def agregar_solicitud(request):
    # Verificar si el usuario está logueado
    cliente_id = request.session.get('cliente_id')
    if not cliente_id:
        messages.error(request, 'Debes iniciar sesión para crear una solicitud.')
        return redirect('mascotas:login')

    cliente = get_object_or_404(Cliente, id=cliente_id)

    if request.method == 'POST':
        form = SolicitudForm(request.POST)
        if form.is_valid():
            solicitud = form.save(commit=False)
            solicitud.cliente = cliente  # 👈 asignar cliente automáticamente
            solicitud.save()
            messages.success(request, 'Tu solicitud ha sido enviada correctamente.')
            return redirect('mascotas:index')  # 👈 redirige al inicio del usuario
        else:
            messages.error(request, 'Corrige los errores del formulario.')
    else:
        form = SolicitudForm()

    return render(request, 'solicitudes/form.html', {'form': form, 'titulo': 'Agregar Solicitud'})


def editar_solicitud(request, id):
    solicitud = get_object_or_404(Solicitud, id=id)
    if request.method == 'POST':
        form = SolicitudForm(request.POST, instance=solicitud)
        if form.is_valid():
            form.save()
            return redirect('mascotas:lista_solicitudes')
    else:
        form = SolicitudForm(instance=solicitud)
    return render(request, 'solicitudes/form.html', {'form': form, 'titulo': 'Editar Solicitud'})


def eliminar_solicitud(request, id):
    solicitud = get_object_or_404(Solicitud, id=id)
    solicitud.delete()
    return redirect('mascotas:lista_solicitudes')

# --- AUTH CASERA (con sesión simple) ---
def login_view(request):
    correo_value = ''
    if request.method == 'POST':
        tipo = request.POST.get('tipo')

        # Admin con clave 1234
        if tipo == 'admin':
            pwd = request.POST.get('password', '')
            if pwd == '1234':
                request.session['is_admin'] = True
                messages.success(request, 'Bienvenido administrador.')
                return redirect('mascotas:admin_dashboard')
            messages.error(request, 'Contraseña de administrador incorrecta.')

        # Cliente por correo
        else:
            correo = request.POST.get('correo', '').strip()
            correo_value = correo
            if not correo:
                messages.error(request, 'Introduce un correo.')
            else:
                try:
                    cliente = Cliente.objects.get(correo=correo)
                    request.session['cliente_id'] = cliente.id
                    messages.success(request, f'Bienvenido {cliente.nombre}.')
                except Cliente.DoesNotExist:
                    messages.error(request, 'Usuario no registrado. Por favor crea una cuenta.')
                except Exception as e:
                    messages.error(request, f'Ocurrió un error al iniciar sesión: {e}')
    return render(request, 'mascotas/login.html', {'correo_value': correo_value})


def logout_view(request):
    request.session.pop('is_admin', None)
    request.session.pop('cliente_id', None)
    return redirect('mascotas:index')


def register_view(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            try:
                cliente = form.save()
                request.session['cliente_id'] = cliente.id
                messages.success(request, 'Cuenta creada correctamente. Ya puedes realizar tu solicitud.')
                return redirect('mascotas:formulario')  # directo a formulario
            except IntegrityError:
                messages.error(request, 'No se pudo crear la cuenta (integridad de datos).')
            except Exception as e:
                messages.error(request, f'Error al crear la cuenta: {e}')
        else:
            messages.error(request, 'Corrige los errores del formulario.')
    else:
        form = ClienteForm()
    return render(request, 'mascotas/register.html', {'form': form})

def admin_dashboard(request):
    if 'is_admin' not in request.session:
        return redirect('mascotas:login')  # 👈 namespace
    total_mascotas = Mascota.objects.count()
    total_clientes = Cliente.objects.count()
    total_solicitudes = Solicitud.objects.count()
    return render(request, 'mascotas/admin.html', {
        'total_mascotas': total_mascotas,
        'total_clientes': total_clientes,
        'total_solicitudes': total_solicitudes,
    })

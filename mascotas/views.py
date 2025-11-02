from django.shortcuts import render, redirect, get_object_or_404
from .models import Mascota, Cliente, Solicitud
from .forms import MascotaForm, ClienteForm, SolicitudForm
from django.contrib import messages
from django.db import IntegrityError

# ---------------- PÁGINAS PÚBLICAS ----------------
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
    cliente_id = request.session.get('cliente_id')
    if not cliente_id:
        messages.error(request, 'Debes iniciar sesión para enviar una solicitud.')
        return redirect('mascotas:login')

    cliente = get_object_or_404(Cliente, id=cliente_id)

    if request.method == 'POST':
        form = SolicitudForm(request.POST)
        if form.is_valid():
            solicitud = form.save(commit=False)
            solicitud.cliente = cliente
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

# ---------------- CRUD MASCOTAS ----------------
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

# ---------------- CRUD CLIENTES ----------------
def lista_clientes(request):
    clientes = Cliente.objects.filter(activo=True)
    return render(request, 'clientes/lista.html', {'clientes': clientes})

def agregar_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            cliente = form.save(commit=False)
            cliente.activo = True
            cliente.save()
            messages.success(request, "Cliente creado correctamente.")
            return redirect('mascotas:lista_clientes')
    else:
        form = ClienteForm()
    return render(request, 'clientes/form.html', {'form': form, 'titulo': 'Agregar Cliente'})

def editar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            cliente = form.save(commit=False)
            cliente.activo = True
            cliente.save()
            messages.success(request, "Cliente actualizado.")
            return redirect('mascotas:lista_clientes')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'clientes/form.html', {'form': form, 'titulo': 'Editar Cliente'})

def eliminar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    cliente.activo = False
    cliente.save()
    messages.warning(request, "Cliente desactivado (no eliminado de la BD).")
    return redirect('mascotas:lista_clientes')

# ---------------- CRUD SOLICITUDES ----------------
def lista_solicitudes(request):
    if 'is_admin' not in request.session:
        return redirect('mascotas:login')

    solicitudes = Solicitud.objects.select_related('cliente', 'mascota').all()
    return render(request, 'solicitudes/lista.html', {'solicitudes': solicitudes})

def agregar_solicitud(request):
    if request.session.get('is_admin'):
        if request.method == 'POST':
            form = SolicitudForm(request.POST)
            if form.is_valid():
                solicitud = form.save(commit=False)
                solicitud.save()
                messages.success(request, 'Solicitud creada correctamente por el administrador.')
                return redirect('mascotas:lista_solicitudes')
            else:
                messages.error(request, 'Corrige los errores del formulario.')
        else:
            form = SolicitudForm()
        return render(
            request,
            'solicitudes/form.html',
            {'form': form, 'titulo': 'Nueva Solicitud (Administrador)', 'es_admin': True}
        )

    cliente_id = request.session.get('cliente_id')
    if not cliente_id:
        messages.error(request, 'Debes iniciar sesión para crear una solicitud.')
        return redirect('mascotas:login')

    cliente = get_object_or_404(Cliente, id=cliente_id)
    if request.method == 'POST':
        form = SolicitudForm(request.POST)
        if form.is_valid():
            solicitud = form.save(commit=False)
            solicitud.cliente = cliente
            solicitud.save()
            messages.success(request, 'Tu solicitud ha sido enviada correctamente.')
            return redirect('mascotas:index')
        else:
            messages.error(request, 'Corrige los errores del formulario.')
    else:
        form = SolicitudForm()
        form.fields.pop('cliente', None)

    return render(
        request,
        'solicitudes/form.html',
        {'form': form, 'titulo': 'Solicitud de Adopción', 'es_admin': False}
    )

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

def cambiar_estado_solicitud(request, id):
    if 'is_admin' not in request.session:
        return redirect('mascotas:login')

    solicitud = get_object_or_404(Solicitud, id=id)
    if request.method == 'POST':
        nuevo_estado = request.POST.get('estado')
        if nuevo_estado in ['Enviado', 'Revisión', 'Aprobado', 'Rechazado']:
            solicitud.estado = nuevo_estado
            solicitud.save()
            messages.success(request, f"Estado actualizado a '{nuevo_estado}'.")
        else:
            messages.warning(request, "Estado no válido.")
    return redirect('mascotas:admin_dashboard')

# ---------------- BÚSQUEDA POR RUT ----------------
def buscar_solicitud_por_rut(request):
    if 'is_admin' not in request.session:
        return redirect('mascotas:login')

    solicitudes = None
    rut_busqueda = ""
    if request.method == 'POST':
        rut_busqueda = request.POST.get('rut')
        solicitudes = Solicitud.objects.filter(cliente__rut=rut_busqueda)
        if not solicitudes.exists():
            messages.warning(request, "No se encontraron solicitudes para ese RUT.")
    return render(request, 'solicitudes/buscar.html', {'solicitudes': solicitudes, 'rut_busqueda': rut_busqueda})

# ---------------- ADMINISTRADOR ----------------
def admin_dashboard(request):
    if 'is_admin' not in request.session:
        return redirect('mascotas:login')

    total_mascotas = Mascota.objects.count()
    total_clientes = Cliente.objects.count()
    total_solicitudes = Solicitud.objects.count()
    solicitudes = Solicitud.objects.select_related('cliente', 'mascota').all()

    return render(request, 'mascotas/admin.html', {
        'total_mascotas': total_mascotas,
        'total_clientes': total_clientes,
        'total_solicitudes': total_solicitudes,
        'solicitudes': solicitudes
    })

# ---------------- LOGIN / LOGOUT / REGISTRO ----------------
def login_view(request):
    if request.method == 'POST':
        correo = request.POST.get('correo')
        password = request.POST.get('password')

        if correo == 'administrador@admin.com' and password == 'admin1234':
            request.session['is_admin'] = True
            messages.success(request, 'Bienvenido administrador.')
            return redirect('mascotas:admin_dashboard')
        else:
            messages.error(request, 'Correo o contraseña incorrectos.')
    return render(request, 'mascotas/login.html')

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
                return redirect('mascotas:formulario')
            except IntegrityError:
                messages.error(request, 'No se pudo crear la cuenta (integridad de datos).')
            except Exception as e:
                messages.error(request, f'Error al crear la cuenta: {e}')
        else:
            messages.error(request, 'Corrige los errores del formulario.')
    else:
        form = ClienteForm()
    return render(request, 'mascotas/register.html', {'form': form})

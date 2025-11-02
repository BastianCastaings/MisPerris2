from django.db import models

class Mascota(models.Model):
    nombre = models.CharField(max_length=100)
    raza = models.CharField(max_length=100)
    edad = models.IntegerField()
    descripcion = models.TextField(blank=True)
    # Útil para la “tienda” de mascotas disponibles
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Cliente(models.Model):
    # Identificación por RUT para consultar estado
    rut = models.CharField(max_length=12, unique=True, blank=True, null=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    direccion = models.CharField(max_length=200, blank=True, null=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        if self.rut:
            return f"{self.rut} - {self.nombre} {self.apellido}"
        return f"{self.nombre} {self.apellido}"


class Solicitud(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    mascota = models.ForeignKey(Mascota, on_delete=models.CASCADE)
    fecha = models.DateField(auto_now_add=True)
    # antes tenías solo estado
    estado = models.CharField(
        max_length=50,
        choices=[
            ('Pendiente', 'Pendiente'),
            ('Aprobada', 'Aprobada'),
            ('Rechazada', 'Rechazada')
        ],
        default='Pendiente'
    )
    descripcion = models.TextField(blank=True, null=True)  # 👈 NUEVO

    def __str__(self):
        return f"{self.cliente.nombre} - {self.mascota.nombre}"


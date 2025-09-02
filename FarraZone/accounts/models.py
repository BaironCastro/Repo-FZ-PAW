from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

#clase que maneja los tipos de usuarios
class TipoUsuario(models.Model):
    tipo = models.CharField(max_length=50)
    def __str__(self):
        return self.tipo

# Clase que maneja la creación de usuarios
class MiAdministradorCuentas(BaseUserManager):
    def create_user(self, nombre, apellido, username, email, password=None, tipo_usuario=None, **extra_fields):
        if not email:
            raise ValueError("El usuario debe tener una dirección de correo electrónico")
        if not username:
            raise ValueError("El usuario debe tener un Nombre de Usuario")
        if not password:
            raise ValueError("El usuario debe tener una Contraseña")
    
        usuario = self.model(
            email=self.normalize_email(email),
            username=username,
            nombre=nombre,
            apellido=apellido,
            is_admin=False,
            is_staff=False,
            is_superadmin=False,
            is_active=True,
            **extra_fields
        )
        usuario.set_password(password)
    
        # Si no se especifica un tipo de usuario, usar uno por defecto
        if tipo_usuario is None:
            tipo_usuario, created = TipoUsuario.objects.get_or_create(tipo='Sin Perfil')
        usuario.tipo_usuario = tipo_usuario
    
        usuario.save(using=self._db)
        return usuario
    
    def create_superuser(self, nombre, apellido, username, email, password=None, **extra_fields):
        if not email:
            raise ValueError("El usuario debe tener una dirección de correo electrónico")
        if not username:
            raise ValueError("El usuario debe tener un Nombre de Usuario")
        if not password:
            raise ValueError("El usuario debe tener una Contraseña")
    
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_active", True)
        extra_fields.setdefault("is_superadmin", True)

        usuario = self.model(
            email=self.normalize_email(email),
            username=username,
            nombre=nombre,
            apellido=apellido,
            **extra_fields
        )
        usuario.set_password(password)
    
        # Crear tipo de usuario por defecto si no existe
        tipo_usuario, created = TipoUsuario.objects.get_or_create(tipo='Superadmin')
        usuario.tipo_usuario = tipo_usuario
    
        usuario.save(using=self._db)
        return usuario

# Clase que maneja la creación de usuarios
class Usuario(AbstractBaseUser, PermissionsMixin):  # Agrego PermissionsMixin

    tipo_usuario = models.ForeignKey(TipoUsuario, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50)
    apellido= models.CharField(max_length=50)
    username= models.CharField(max_length=50, unique=True)
    email= models.EmailField(max_length=100, unique=True)
    telefono = models.CharField(max_length=15, blank=True, null=True)

    # requeridos
    fecha_registro = models.DateTimeField(auto_now_add=True)
    ultimo_login = models.DateTimeField(auto_now_add=True)
    is_admin = models.BooleanField(default=False) # siempre se deben dejar en ingles
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)  # Cambiar a True para permitir inicios de sesión
    is_superadmin = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'nombre', 'apellido']

    objects = MiAdministradorCuentas()

    def __str__(self):
        return self.email

    def es_reservador(self):
        return hasattr(self, 'reservador')

    def es_gestor(self):
        return hasattr(self, 'gestorbar')

    @property
    def tipo_usuario_display(self):
        if self.tipo_usuario:
            return self.tipo_usuario.tipo
        elif self.es_reservador:
            return 'Reservador'
        elif self.es_gestor:
            return 'Gestor de Bar'
        return 'Sin perfil'

    def has_perm(self, perm, obj=None):
        return self.is_admin or self.is_superadmin

    def has_module_perms(self, app_label):
        return True

# Clase que maneja la creación de reservadores
class Reservador(models.Model):

    GENEROS = [
        ('M', 'Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otro')
    ]
    
    TIPOS_DOCUMENTO = [
        ('CEDULA', 'Cédula'),
        ('PASAPORTE', 'Pasaporte'),
        ('EXTRANJERIA', 'Cédula de Extranjería')
    ]
    
    
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE)
    fecha_nacimiento = models.DateField()
    genero = models.CharField(max_length=1, choices=GENEROS, blank=True)
    tipo_documento = models.CharField(max_length=15, choices=TIPOS_DOCUMENTO)
    documento = models.CharField(max_length=50)
    saldo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def get_genero_display(self):
        return dict(self.GENEROS).get(self.genero, '')

    def get_tipo_documento_display(self):
        return dict(self.TIPOS_DOCUMENTO).get(self.tipo_documento, '')

    def get_documento(self):
        return self.documento

    class Meta:
        verbose_name = 'Reservador'
        verbose_name_plural = 'Reservadores'




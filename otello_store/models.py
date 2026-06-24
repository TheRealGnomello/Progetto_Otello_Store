from django.db import models
from django.contrib.auth.models import User, AbstractUser
from django.contrib.auth.base_user import BaseUserManager


# Create your models here.
class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    descrizione = models.TextField()

    def __str__(self):
        return self.nome


class Prodotto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    nome = models.CharField(max_length=200)
    descrizione = models.TextField()
    prezzo = models.DecimalField(max_digits=6, decimal_places=2)
    immagine = models.ImageField(upload_to='prodotti', blank=True, null=True)
    disponibile = models.BooleanField(default=True)

    def __str__(self):
        return self.nome


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Users must have an email address')
        email = self.normalize_email(email)
        user = self.model(email=email, username=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)


class CustomUser(AbstractUser):
    email = models.EmailField('email address', unique=True)
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    objects = CustomUserManager()

    @property
    def nome_visualizzato(self):
        nome = self.email.split('@')[0].split('.')[0]
        return nome.capitalize()





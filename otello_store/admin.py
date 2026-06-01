from django.contrib import admin

# Register your models here.
from .models import Prodotto, Categoria
admin.site.register(Prodotto)
admin.site.register(Categoria)
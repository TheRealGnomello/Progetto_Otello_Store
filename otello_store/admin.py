from django.contrib import admin
from .models import Prodotto, Categoria, CustomUser

admin.site.register(Prodotto)
admin.site.register(Categoria)
admin.site.register(CustomUser)

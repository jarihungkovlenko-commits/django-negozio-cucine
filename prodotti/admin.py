from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Categoria, Prodotto, ImmagineProdotto

admin.site.register(Categoria)
admin.site.register(Prodotto)
admin.site.register(ImmagineProdotto)

from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Preventivo, VocePreventivo

admin.site.register(Preventivo)
admin.site.register(VocePreventivo)

from django.db import models

# Create your models here.
from django.db import models

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    cognome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)
    
    def __str__(self):
        return f"{self.nome} {self.cognome}"

class Appuntamento(models.Model):
    TIPO_CHOICES = [
        ('consulenza', 'Consulenza'),
        ('rilievo', 'Rilievo Misure'),
        ('altro', 'Altro'),
    ]
    
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    data_ora = models.DateTimeField()
    tipo_consulenza = models.CharField(max_length=20, choices=TIPO_CHOICES)
    note = models.TextField(blank=True)
    
    def __str__(self):
        return f"Appuntamento {self.cliente} - {self.data_ora}"

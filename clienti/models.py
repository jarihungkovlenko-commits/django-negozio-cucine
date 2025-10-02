from django.db import models

# Create your models here.
from django.db import models

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    cognome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)
    indirizzo = models.CharField(max_length=255, blank=True)
    citta = models.CharField(max_length=100, blank=True)
    provincia = models.CharField(max_length=2, blank=True)
    cap = models.CharField(max_length=5, blank=True)
    
    class Meta:
        verbose_name_plural = "Clienti"
    
    def __str__(self):
        return f"{self.cognome} {self.nome}"
    
    def get_nome_completo(self):
        """Restituisce nome e cognome"""
        return f"{self.nome} {self.cognome}"
    
    def get_indirizzo_completo(self):
        """Restituisce l'indirizzo completo formattato"""
        if self.indirizzo:
            return f"{self.indirizzo}, {self.cap} {self.citta} ({self.provincia})"
        return "Indirizzo non disponibile"

class Appuntamento(models.Model):
    TIPO_CHOICES = [
        ('consulenza', 'Consulenza'),
        ('rilievo', 'Rilievo Misure'),
        ('sopralluogo', 'Sopralluogo'),
    ]
    
    STATO_CHOICES = [
        ('richiesto', 'Richiesto'),
        ('confermato', 'Confermato'),
        ('completato', 'Completato'),
        ('annullato', 'Annullato'),
    ]
    
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='appuntamenti')
    data_ora = models.DateTimeField()
    tipo_consulenza = models.CharField(max_length=20, choices=TIPO_CHOICES, default='consulenza')
    stato = models.CharField(max_length=20, choices=STATO_CHOICES, default='richiesto')
    note = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Appuntamenti"
        ordering = ['-data_ora']
    
    def __str__(self):
        return f"{self.cliente} - {self.data_ora.strftime('%d/%m/%Y %H:%M')}"
    
    def is_passato(self):
        """Verifica se l'appuntamento è già passato"""
        from django.utils import timezone
        return self.data_ora < timezone.now()


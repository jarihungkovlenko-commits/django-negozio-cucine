from django.db import models

# Create your models here.
from django.db import models
from clienti.models import Cliente
from prodotti.models import Prodotto

class Preventivo(models.Model):
    STATO_CHOICES = [
        ('bozza', 'Bozza'),
        ('inviato', 'Inviato'),
        ('accettato', 'Accettato'),
    ]
    
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    data_creazione = models.DateTimeField(auto_now_add=True)
    stato = models.CharField(max_length=20, choices=STATO_CHOICES, default='bozza')
    totale_stimato = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def __str__(self):
        return f"Preventivo #{self.id} - {self.cliente}"

class VocePreventivo(models.Model):
    preventivo = models.ForeignKey(Preventivo, on_delete=models.CASCADE, related_name='voci')
    prodotto = models.ForeignKey(Prodotto, on_delete=models.CASCADE)
    quantita = models.PositiveIntegerField(default=1)
    prezzo_unitario_finale = models.DecimalField(max_digits=8, decimal_places=2)
    
    def __str__(self):
        return f"{self.prodotto.nome} x{self.quantita}"

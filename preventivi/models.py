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
        ('rifiutato', 'Rifiutato'),
    ]
    
    cliente = models.ForeignKey('clienti.Cliente', on_delete=models.CASCADE, related_name='preventivi')
    data_creazione = models.DateTimeField(auto_now_add=True)
    stato = models.CharField(max_length=20, choices=STATO_CHOICES, default='bozza')
    totale_stimato = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    note = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Preventivi"
        ordering = ['-data_creazione']
    
    #da riga 20 a 40 cambiamento di stato giovanna spina 2-10
    def __str__(self):
        return f"Preventivo #{self.id} - {self.cliente}"
    
    
    def cambia_stato(self, nuovo_stato):
        stati_validi = ['bozza', 'inviato', 'accettato']
        stato_attuale = self.stato
        if stati_validi.index(nuovo_stato) < stati_validi.index(stato_attuale):
            raise ValueError(f"Non è permesso tornare indietro nello stato da {stato_attuale} a {nuovo_stato}")
        self.stato = nuovo_stato
        self.save()


    def calcola_totale(self):
        """Calcola il totale sommando tutte le voci del preventivo"""
        totale = sum(voce.get_totale_voce() for voce in self.voci.all())
        return totale
    
    def aggiorna_totale(self):
        """Aggiorna il campo totale_stimato"""
        self.totale_stimato = self.calcola_totale()
        self.save()
    
    def get_totale_formattato(self):
        """Restituisce il totale formattato con il simbolo €"""
        return f"€ {self.totale_stimato:,.2f}"
    
    def get_numero_voci(self):
        """Restituisce il numero di voci nel preventivo"""
        return self.voci.count()

# ⬇️ AGGIUNTA QUESTA CLASSE QUI SOTTO ⬇️


class VocePreventivo(models.Model):
    preventivo = models.ForeignKey(Preventivo, on_delete=models.CASCADE, related_name='voci')
    prodotto = models.ForeignKey('prodotti.Prodotto', on_delete=models.CASCADE)
    quantita = models.PositiveIntegerField(default=1)
    prezzo_unitario_finale = models.DecimalField(max_digits=10, decimal_places=2)
    note = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Voci Preventivo"
    
    def __str__(self):
        return f"{self.prodotto.nome} x {self.quantita}"
    
    def get_totale_voce(self):
        """Calcola il totale di questa voce (prezzo * quantità)"""
        return self.prezzo_unitario_finale * self.quantita
    
    def get_totale_formattato(self):
        """Restituisce il totale formattato con il simbolo €"""
        return f"€ {self.get_totale_voce():,.2f}"
    
    def save(self, *args, **kwargs):
        """Override del metodo save per aggiornare automaticamente il totale del preventivo"""
        # Se non è stato specificato un prezzo, usa quello del prodotto
        if not self.prezzo_unitario_finale:
            self.prezzo_unitario_finale = self.prodotto.prezzo_base
        
        super().save(*args, **kwargs)
        
        # Dopo aver salvato, aggiorna il totale del preventivo genitore
        self.preventivo.aggiorna_totale()
    
    def delete(self, *args, **kwargs):
        """Override del metodo delete per aggiornare il totale quando si cancella una voce"""
        preventivo = self.preventivo
        super().delete(*args, **kwargs)
        preventivo.aggiorna_totale()
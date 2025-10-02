from django.db import models

# Create your models here.
from django.db import models

class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    descrizione = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Categorie"
    
    def __str__(self):
        return self.nome

class Prodotto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='prodotti')
    nome = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    descrizione = models.TextField()
    prezzo_base = models.DecimalField(max_digits=10, decimal_places=2)
    disponibile = models.BooleanField(default=True)
    
    class Meta:
        verbose_name_plural = "Prodotti"
    
    def __str__(self):
        return self.nome
    
    def get_prezzo_formattato(self):
        """Restituisce il prezzo formattato con il simbolo €"""
        return f"€ {self.prezzo_base:,.2f}"

class ImmagineProdotto(models.Model):
    prodotto = models.ForeignKey(Prodotto, on_delete=models.CASCADE, related_name='immagini')
    immagine = models.ImageField(upload_to='prodotti/')
    alt_text = models.CharField(max_length=200)
    
    class Meta:
        verbose_name_plural = "Immagini Prodotti"
    
    def __str__(self):
        return f"Immagine di {self.prodotto.nome}"
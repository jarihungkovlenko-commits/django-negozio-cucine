from django.db import models

# Create your models here.
from django.db import models

class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    
    def __str__(self):
        return self.nome

class Prodotto(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    nome = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    descrizione = models.TextField()
    prezzo_base = models.DecimalField(max_digits=8, decimal_places=2)
    disponibile = models.BooleanField(default=True)
    
    def __str__(self):
        return self.nome

class ImmagineProdotto(models.Model):
    prodotto = models.ForeignKey(Prodotto, on_delete=models.CASCADE, related_name='immagini')
    file_immagine = models.ImageField(upload_to='prodotti/')
    alt_text = models.CharField(max_length=200)
    
    def __str__(self):
        return f"Immagine di {self.prodotto.nome}"

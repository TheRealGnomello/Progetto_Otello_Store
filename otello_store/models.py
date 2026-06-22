from django.db import models

# Create your models here.
class Categoria (models.Model):
    nome = models.CharField(max_length=100)
    descrizione=models.TextField()
    def __str__(self):
        return self.nome

class Prodotto(models.Model):
    categoria=models.ForeignKey(Categoria, on_delete=models.CASCADE)
    nome = models.CharField(max_length=200)
    descrizione=models.TextField()
    prezzo=models.DecimalField(max_digits=6,decimal_places=2)
    immagine=models.ImageField(upload_to='prodotti',blank=True,null=True)
    disponibile=models.BooleanField(default=True)
    def __str__(self):
        return self.nome



from django.db import models
from django.conf import settings
from otello_store.models import Prodotto


class Carrello(models.Model):
    utente = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"carrello di {self.utente.nome_visualizzato}"


class ElementoCarrello(models.Model):
    carrello = models.ForeignKey(Carrello, on_delete=models.CASCADE, related_name='elementi')
    prodotto = models.ForeignKey(Prodotto, on_delete=models.CASCADE)
    quantita = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantita}x {self.prodotto.nome}"

    def get_prezzo_totale_parziale(self):
        return self.quantita * self.prodotto.prezzo

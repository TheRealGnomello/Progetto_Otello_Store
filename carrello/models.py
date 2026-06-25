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


class Ordine(models.Model):
    utente = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    data_creazione = models.DateTimeField(auto_now_add=True)
    totale = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    completato = models.BooleanField(default=True)

    def __str__(self):
        return f"Ordine #{self.id} - {self.utente.username} ({self.data_creazione.strftime('%d/%m/%Y')})"


class ElementoOrdine(models.Model):
    ordine = models.ForeignKey(Ordine, related_name='elementi', on_delete=models.CASCADE)
    prodotto = models.ForeignKey(Prodotto, on_delete=models.SET_NULL, null=True)

    quantita = models.PositiveIntegerField(default=1)
    prezzo_acquistato = models.DecimalField(max_digits=10, decimal_places=2)

    def get_totale_riga(self):
        return self.prezzo_acquistato * self.quantita

    def __str__(self):
        nome_prod = self.prodotto.nome if self.prodotto else "Prodotto rimosso dal catalogo"
        return f"{self.quantita}x {nome_prod} (Ordine #{self.ordine.id})"

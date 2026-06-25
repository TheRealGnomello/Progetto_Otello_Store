from django.contrib import admin
from .models import Carrello, ElementoCarrello, Ordine, ElementoOrdine

admin.site.register(Carrello)
admin.site.register(ElementoCarrello)


class ElementoOrdineInline(admin.TabularInline):
    model = ElementoOrdine
    extra = 0
    readonly_fields = ['prodotto', 'quantita', 'prezzo_acquistato', 'get_totale_riga']


@admin.register(Ordine)
class OrdineAdmin(admin.ModelAdmin):
    list_display = ['id', 'utente', 'data_creazione', 'totale', 'completato']
    list_filter = ['completato', 'data_creazione']
    inlines = [ElementoOrdineInline]

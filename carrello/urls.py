from django.urls import path
from . import views

urlpatterns = [
    path('', views.dettaglio_carrello, name='dettaglio_carrello'),
    path('aggiungi/<int:prodotto_id>/', views.aggiungi_al_carrello, name='aggiungi_al_carrello'),
    path('rimuovi/<int:elemento_id>/', views.rimuovi_dal_carrello, name='rimuovi_dal_carrello'),
    path('checkout/', views.procedi_acquisto, name='procedi_acquisto'),
    path('ordini/', views.storico_ordini, name='storico_ordini'),
]

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from otello_store.models import Prodotto
from .models import Carrello, ElementoCarrello, Ordine, ElementoOrdine


@login_required
def dettaglio_carrello(request):
    carrello, created = Carrello.objects.get_or_create(utente=request.user)
    return render(request, 'carrello.html', {'carrello': carrello})


@login_required
def aggiungi_al_carrello(request, prodotto_id):
    carrello, created = Carrello.objects.get_or_create(utente=request.user)
    prodotto = get_object_or_404(Prodotto, id=prodotto_id)

    elemento, elemento_creato = ElementoCarrello.objects.get_or_create(
        carrello=carrello,
        prodotto=prodotto
    )
    if not elemento_creato:
        elemento.quantita += 1
        elemento.save()
    return redirect('dettaglio_carrello')


@login_required
def rimuovi_dal_carrello(request, elemento_id):
    elemento = get_object_or_404(ElementoCarrello, id=elemento_id, carrello__utente=request.user)
    elemento.delete()

    return redirect('dettaglio_carrello')

@login_required
def procedi_acquisto(request):
    carrello = get_object_or_404(Carrello, utente=request.user)
    elementi = carrello.elementi.all()

    if not elementi.exists():
        return redirect('dettaglio_carrello')

    totale_ordine = sum(item.get_prezzo_totale_parziale() for item in elementi)

    nuovo_ordine = Ordine.objects.create(
        utente=request.user,
        totale=totale_ordine
    )

    for item in elementi:
        ElementoOrdine.objects.create(
            ordine=nuovo_ordine,
            prodotto=item.prodotto,
            quantita=item.quantita,
            prezzo_acquistato=item.prodotto.prezzo
        )

    elementi.delete()

    return render(request, 'acquisto_completato.html', {'ordine': nuovo_ordine})

@login_required
def storico_ordini(request):
    ordini = Ordine.objects.filter(utente=request.user).order_by('-data_creazione')
    return render(request, 'storico_ordini.html', {'ordini': ordini})
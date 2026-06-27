# Otello Store - Negozio per Cani

**Studente:** Alessandro Quondam Matteo
**Matricola**: 7133755
**Tipo di Progetto:** Full-Stack Web Application (Traccia 1: E-commerce Store)
**Framework Utilizzato:** Django

## Descrizione

Otello Store è un'applicazione web e-commerce completa dedicata alla vendita di articoli per cani. Il nome è stato preso
ispirandomi al nome del mio cane. Il progetto implementa un catalogo dinamico, la gestione del carrello, la creazione di
ordini e la gestione del profilo utente, garantendo un'esperienza completa di acquisto.

## Funzionalità e Ruoli

Il sistema gestisce l'accesso tramite ruoli distinti:

* **Customer (Utente Standard):** Può navigare nel catalogo, aggiungere prodotti al carrello, procedere al checkout e
  consultare lo storico dei propri ordini personali.
* **Store Manager (Staff):** Ha i permessi per gestire i prodotti (operazioni CRUD), le categorie e visualizzare gli
  ordini.
* **Superuser:** Amministratore di sistema con accesso totale.

## Istruzioni di Installazione Locale

1. Indirizzo repository: https://github.com/TheRealGnomello/Progetto_Otello_Store
2. Crea un ambiente virtuale e attivalo.
3. Installa le dipendenze necessarie: `pip install -r requirements.txt`
4. Applica le migrazioni: `python manage.py migrate`
5. Avvia il server di sviluppo: `python manage.py runserver`

## Database e Dati di Prova

Il repository include il file database `db.sqlite3` pre-popolato con dati realistici (16 prodotti e 4 categorie) per
poter esplorare l'applicazione immediatamente senza configurazioni aggiuntive.

## Account Demo

Per testare le funzionalità, utilizzare le seguenti credenziali:

* **Account Superuser:**
    * Email: `superuser@fittizio.it`
    * Password: `Sonounsuperuserfittizio`
    * Ruolo: Amministratore totale

* **Account Store Manager:**
    * Email: `manager@otellostore.com`
    * Password: `managerOtelloStore`
    * Ruolo: Staff (gestione catalogo e ordini)

* **Account Cliente:**
    * Email: `cliente@demo.it`
    * Password: `Sonounclientefittizio`
    * Ruolo: Customer standard

## Scenario di Test Consigliato

1. **Test Lato Cliente:** Effettuare il login con l'account `cliente@demo.it`. Dalla homepage, navigare tra le
   categorie, aggiungere un prodotto al carrello e cliccare su "Procedi all'Acquisto". Verificare l'ordine salvato in "I
   Miei Ordini".
2. **Test Lato Manager:** Effettuare il logout e accedere con l'account `manager@otellostore.com`. Navigare nella
   homepage e testare le funzionalità CRUD aggiungendo un nuovo articolo o modificando un prodotto esistente tramite gli
   appositi pulsanti riservati allo staff.

## Link al Deploy

L'applicazione è navigabile online al seguente indirizzo:
progettootellostore-production.up.railway.app
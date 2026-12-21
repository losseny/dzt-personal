# DEC-12 Bonnen in de Uren-app

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in Mijn week van de Uren-app staan per dag de bonnen; met + Bon voegt de medewerker een bon toe, een tik op een bon past hem aan zolang de week open is, anders opent het bestand.
- **Stand in v1:** aan; geen flag (`urenapp/urenapp.js:211-213`).
- **Wie:** `decl.eigen` (`urenapp/urenapp.js:302`).
- **Schermen:** Uren-app, Mijn week: knop + Bon (`urenapp/urenapp.js:626`), `bonRij` op de dagkaart (`urenapp/urenapp.js:273-276`, `urenapp/urenapp.js:506`), `bonVenster` (`urenapp/urenapp.js:232-270`).
- **Routes, functie of taak:** `GET`, `POST`, `PUT` en `DELETE /api/declaraties` en `GET /api/declaraties/:id/bon` (`urenapp/urenapp.js:255-256`, `urenapp/urenapp.js:262`, `urenapp/urenapp.js:269`, `urenapp/urenapp.js:302`).
- **Regels:**
  - Verschil met Command: soort en betaalwijze als keuzelijst; geen veld toelichting (de bestaande toelichting gaat ongewijzigd mee) (`urenapp/urenapp.js:241`, `urenapp/urenapp.js:253-254`).
  - De datum ligt binnen de getoonde week, ook later dan vandaag (`urenapp/urenapp.js:235`).
  - Het scherm controleert dat de btw niet boven het bedrag ligt (`urenapp/urenapp.js:249`).
  - Opslaan wacht hooguit 60 seconden (`urenapp/urenapp.js:255-256`).
  - Alleen met verbinding: een bon wacht niet in de rij en staat niet in de kopie op het toestel (`urenapp/urenapp.js:213`).
  - Bij geen recht of een fout van de route: geen knop en geen lijst (`urenapp/urenapp.js:301-302`).
  - De stand van het akkoord staat als tekst achter de bon (`urenapp/urenapp.js:276`).
  - Een parkeerbon aan een rit koppelen kan hier niet (DEC-06).
- **Gegevens:** via de routes.
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bonVenster`, `bonRij`, `bonLezen` | `urenapp/urenapp.js:232`, `urenapp/urenapp.js:273`, `urenapp/urenapp.js:220` |
| Laden en knop | `urenapp/urenapp.js:302`, `urenapp/urenapp.js:626` |

# WSC-04 Van adres naar scherm: de router

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het deel na `#` in het adres bepaalt welk scherm de schil tekent. Bij elke wijziging van dat deel tekent `toon()` het scherm opnieuw, zet de titel in de balk en in het tabblad en haalt de stand van de timer op.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen; sommige schermen alleen met een recht (zie Regels).
- **Schermen:** alle schermen in de schil; de lijst met hun module staat in [werk-scherm.md](../../werk-scherm.md).
- **Routes, functie of taak:** `toon()` (`werk/scherm.js:4987-5025`); bij elke beurt `GET /api/timer` (`werk/scherm.js:5003`); de luisteraar op `hashchange` (`werk/scherm.js:5065`).
- **Regels:**
  - De volgorde van de keuze (`werk/scherm.js:4992-4995`): `#uitbak` voor iedereen; een partner op elke hash buiten Projecten, een project, Bespreken en documentatie gaat naar Projecten; leeg is Projecten op `projecten.` met `werk.gebruiken`, anders Mijn werk; dan de vaste namen en patronen; alles wat overblijft is een ticket.
  - Schermen met een recht in de router: Projecten, project, documentatie en Bespreken met `werk.gebruiken` of als partner; Tickets, Wie doet wat, Dev en Gedeeld met `werk.gebruiken`; Beheer en de overdracht met `werk.beheren`; Beveiliging niet voor een partner (`werk/scherm.js:4991`, `werk/scherm.js:4994-4995`). Zonder het recht valt de hash door naar het ticketdetail.
  - Een ticket opent op de sleutel in hoofdletters of op `id/<n>` (`werk/scherm.js:5006`).
  - Een nieuwere `toon()` wint: `toonNr` laat een tragere oudere beurt niets meer tekenen (`werk/scherm.js:4986-4988`, `werk/scherm.js:5007`, `werk/scherm.js:5011`).
  - Voor het tekenen ruimt de router een lopende sleep op (`werk/scherm.js:4989`); buiten Tickets gaat de kiesstand voor een bulkactie uit (`werk/scherm.js:5001`); buiten de projectpagina vervalt de terugweg naar Mijn werk (`werk/scherm.js:5000`).
  - De titel in de balk is de naam uit het menu, Beveiliging, Gedeeld uit WhatsApp, Wacht op verbinding of Ticket; behalve op een project of documentatie krijgt het tabblad dezelfde titel (`werk/scherm.js:4998-4999`).
  - Bij een nieuwe hash scrolt de pagina naar boven (`werk/scherm.js:5065`).
  - Na Wacht op verbinding of een documentatiescherm tekent de offlinebalk het scherm opnieuw als er iets verstuurd is, maar niet als een tekstvak niet-bewaarde tekst heeft (`werk/scherm.js:125-128`).
- **Gegevens:** geen tabellen; de timer komt uit de module Uren.
- **Toets:** `werk/toets-offline.mjs:143` (niet hertekenen met niet-bewaarde tekst).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toon`, `toonNr` | `werk/scherm.js:4986-4987` |
| De keuze van het scherm | `werk/scherm.js:4992-4995` |
| Het aanroepen van het scherm | `werk/scherm.js:5004-5006` |
| De menuknop bij het scherm | `werk/scherm.js:4996` |

# ZOE-22 Het venster Inbox: de lijst van meldingen

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een tik op het belletje opent een venster met de meldingen. Elke regel toont de soort, wie het deed, hoe lang geleden, de titel en bij een taak of ticket de status en de deadline.
- **Stand in v1:** aan.
- **Wie:** wie het belletje heeft ([ZOE-21](zoe-21-het-belletje-met-teller.md)).
- **Schermen:** `dialog.inbox-venster` op elke pagina met het belletje (`inbox/inbox.js:47-53`).
- **Routes, functie of taak:** `teken` (`inbox/inbox.js:248-347`) en `klaarTeken` (`inbox/inbox.js:348-352`); bij het openen `haal` (`inbox/inbox.js:355`).
- **Regels:**
  - De titel van het venster is "Inbox", of "Berichten" als het chat-icoon er is ([ZOE-24](zoe-24-berichten-tabbladen-chat-en-notificaties.md)) (`inbox/inbox.js:253`).
  - De eerste regel van een melding: "Melding" of "Chat", het label van de soort uit `SOORT`, de naam van wie het deed en de tijd (`inbox/inbox.js:17-19`, `inbox/inbox.js:325`). Een soort zonder label toont de naam van de soort zelf (`inbox/inbox.js:325`).
  - Een melding van de soort `taak` waarvan de titel met "Nieuw in Triage" begint, heet "Triage" (`inbox/inbox.js:325`).
  - De tijd: "net", minuten, uren of een datum met dag en maand (`inbox/inbox.js:113-119`).
  - Een titel kan uit meer regels bestaan; de eerste is de titel, de rest staat eronder (`inbox/inbox.js:323-326`).
  - De mens vooraan: bij een melding van de app `service` met de soort `taak` of `opmerking`, een titel die met een ticketsleutel begint en een bekende afzender, wordt de titel "<voornaam> zette <sleutel> op je naam" of "<voornaam> vraagt iets op <sleutel>", met de titel van het ticket eronder. Alleen de weergave (`inbox/inbox.js:6-9`).
  - Bij een status staat een label uit `STATUS`; een deadline voor vandaag krijgt de klasse `laat` (`inbox/inbox.js:180-181`, `inbox/inbox.js:327-328`).
  - Ongelezen regels hebben de klasse `nieuw`, gelezen regels `gelezen` (`inbox/inbox.js:320`).
  - Zijn er 50 of meer regels, dan staat onderaan "De 50 nieuwste staan hier; N ongelezen in totaal." (`inbox/inbox.js:339-340`).
  - Lege lijst: "Niets nieuw." (`inbox/inbox.js:346`).
  - Sluiten: de knop (een kruis op de telefoon, het woord op de computer), Escape of een tik naast het paneel; de focus gaat terug naar de knop die het venster opende (`inbox/inbox.js:50-53`, `inbox/inbox.js:278-284`).
  - Terwijl het venster open is, heeft `html` de klasse `inbox-open`, zodat de pagina erachter niet meescrolt (`inbox/inbox.js:51-53`, `inbox/inbox.js:355`).
  - Na verversen blijft de focus in het paneel (`inbox/inbox.js:350-351`).
  - Een deel van de stijl zet het script zelf in de pagina; de kop noemt als reden dat `dzt-app.css` een vaste kopie is (`inbox/inbox.js:38-46`).
- **Gegevens:** geen eigen opslag.
- **Toets:** `inbox/toets.mjs` (regels 276-285: de functie `mensKop` uit de bron van `inbox.js`). Voor de rest van het venster geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `teken` | `inbox/inbox.js:248` |
| `mensKop` | `inbox/inbox.js:9` |
| `SOORT` (labels) | `inbox/inbox.js:17-19` |
| `STATUS` (labels) | `inbox/inbox.js:180` |
| `wanneer` | `inbox/inbox.js:113` |
| Het venster | `inbox/inbox.js:47-53` |
| Stijl in het gedeelde stijlblad | `dzt-app.css:425`, `dzt-app.css:490-494` |

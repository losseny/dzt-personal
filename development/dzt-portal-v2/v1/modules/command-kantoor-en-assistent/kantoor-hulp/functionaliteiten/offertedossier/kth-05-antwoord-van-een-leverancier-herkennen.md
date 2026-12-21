# KTH-05 Antwoord van een leverancier herkennen: prijs of antwoord

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** komt er een antwoord van de leverancier, dan zet het systeem de inkoopvraag op prijs (er staat een bedrag in euro's in het nieuwe deel van de mail) of op antwoord (geen bedrag: de eigenaar moet het lezen).
- **Stand in v1:** aan zolang de motor van het Kantoor loopt (zie KTH-04); niet afhankelijk van werkdag of tijd. `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm; de kaart van KTH-01 toont groen (prijs binnen) of blauw (antwoord zonder prijs) (`kantoor/dossier.mjs:134-135`).
- **Routes, functie of taak:** `dossierRonde`, stap 2 (`kantoor/dossier.mjs:65-77`).
- **Regels:** alleen inkoopvragen op `wacht` of `antwoord` (`kantoor/dossier.mjs:73`); een rij op `prijs` verandert niet meer. Het nieuwste inkomende, niet gewiste bericht na `verstuurd_op`, niet van het domein van het eigen postvak (`kantoor/dossier.mjs:68-69`), in dezelfde Gmail-thread of met het offertenummer in het onderwerp van het domein van de leverancier (`kantoor/dossier.mjs:70-71`). Alleen als het nieuwer is dan `laatste_antwoord_op` (`kantoor/dossier.mjs:73`). Prijs als `BEDRAG` een bedrag vindt in `eigenDeel` (de tekst vóór het eerste citaat) (`kantoor/dossier.mjs:74`, `kantoor/offerte-binnen.mjs:20`, `kantoor/offerte-binnen.mjs:22`, `kantoor/offerte-binnen.mjs:28`).
- **Gegevens:** leest `mail_messages`, `mail_threads`, `mailboxes`, `offerte`; schrijft `offerte_inkoop.stand` en `laatste_antwoord_op`.
- **Toets:** `kantoor/toets-dossier.mjs:90-94`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dossierRonde` stap 2 | `kantoor/dossier.mjs:65` |
| `BEDRAG`, `CITAAT`, `eigenDeel` | `kantoor/offerte-binnen.mjs:20`, `kantoor/offerte-binnen.mjs:22`, `kantoor/offerte-binnen.mjs:28` |

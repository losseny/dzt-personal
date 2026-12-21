# DEL-06 De lijst Gedeeld uit WhatsApp

**Module:** [Gedeeld uit WhatsApp](../gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet in Werk de open berichten met hun stand en per bericht met een voorstel een formulier om het ticket te maken; daaronder de laatst afgehandelde berichten.
- **Stand in v1:** aan; geen flag in de code (`deel/routes.mjs:88-95`, `werk/scherm.js:937-995`). Er is geen knop in het menu van Werk (`werk/scherm.js:4949`, `werk/scherm.js:4953`, `werk/scherm.js:4958`); het scherm opent via het kaartje (DEL-07), via DEL-02 of met `#gedeeld`. `[gecontroleerd]`.
- **Wie:** de route alleen voor de eigenaar (`deel/routes.mjs:89`); de app toont de pagina aan wie `werk.gebruiken` heeft (`werk/scherm.js:4995`, `werk/scherm.js:5031`). Voor een ander geeft de route 404 en toont de pagina "Dit bestaat niet (meer), of het is niet voor jou." met een link naar Mijn werk (`werk/scherm.js:5022-5023`).
- **Schermen:** Werk, `#gedeeld`, titel "Gedeeld uit WhatsApp" (`werk/scherm.js:4998`).
- **Routes, functie of taak:** `GET /api/gedeeld` (`deel/routes.mjs:88-95`); `gedeeld()` in `werk/scherm.js:937-995`.
- **Regels:**
  - Open zijn de statussen `wacht`, `bezig`, `klaar` en `fout`, nieuwste eerst, hooguit 200; per bericht ook `hangt` (op `bezig` en `bezig_op` meer dan tien minuten geleden) (`deel/routes.mjs:77`, `deel/routes.mjs:90-91`).
  - Afgehandeld zijn `ticket` en `weg`, nieuwste eerst, hooguit 20, met de sleutel van het ticket (`deel/routes.mjs:92-93`).
  - Per open bericht: de tijd en de tekst. Op `wacht` of `bezig` zonder `hangt` staat "Wordt voorgesteld…" (`werk/scherm.js:961`). Op `fout` of als hij hangt: "Voorstellen lukte niet (<code>)." of "Dit blijft al lang hangen." met de knoppen Opnieuw (DEL-10) en Weg (DEL-09) (`werk/scherm.js:962-965`).
  - Op `klaar`: velden Titel, Klant (geen of een actieve klant), Omschrijving, Prioriteit (Geen, Urgent, Hoog, Normaal, Laag) en Wie (niemand, dan Triage, of iemand uit het team). Het voorstel vult ze; de omschrijving is het voorstel plus "Gedeeld bericht:" met de tekst (`werk/scherm.js:966-975`, `werk/scherm.js:189`). "Lijkt niet zakelijk" als `zaak` false is, "Waarom: …" als er een reden is en de regel "Het ticket blijft intern; de klant krijgt niets." (`werk/scherm.js:976-981`). Knoppen Maak ticket (DEL-08) en Weg (`werk/scherm.js:982-985`).
  - Wat de eigenaar aanpast blijft in het geheugen van de pagina staan als het scherm opnieuw tekent (`werk/scherm.js:925`, `werk/scherm.js:967-970`).
  - Staat er iets op `wacht` of `bezig`, dan vraagt de pagina elke 4000 ms de lijst opnieuw, niet als de pagina verborgen is; ze tekent pas opnieuw als een status veranderde en er niet in een veld wordt getypt; weg van `#gedeeld` stopt het (`werk/scherm.js:940-952`).
  - Afgehandeld staat ingeklapt met per regel de tijd, de link naar het ticket of het label Weg en de eerste 140 tekens van de tekst (`werk/scherm.js:987-993`).
  - Zonder open berichten: "Niets open. Deel een bericht uit WhatsApp met Naar DZT." (`werk/scherm.js:990`).
  - De pagina laadt daarnaast `laadLijsten()` (klanten) en `GET /api/werk?filter=mijn` (het team) (`werk/scherm.js:939`).
- **Gegevens:** leest `deelbericht` en `werkitem` (sleutel).
- **Toets:** `deel/toets.mjs:110-116` (alleen de eigenaar, volgorde), `deel/toets.mjs:169-171` (afgehandeld); `werk/toets-offline.mjs:134` (volgorde bij delen). Het scherm zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/gedeeld'` | `deel/routes.mjs:88` |
| `gedeeld()` | `werk/scherm.js:937` |
| De peiling | `werk/scherm.js:942` |
| De router | `werk/scherm.js:4995`, `werk/scherm.js:5006` |

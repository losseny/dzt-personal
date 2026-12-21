# VND-63 Het dagplan en de regels op locatie

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de rest van de dag in gewone zinnen: eerst klein werk, dan elke afspraak met één regel context; bij een training of bezoek op locatie de plek, de reistijd, uiterlijk vertrek, krap of botst, wat geregeld is (toegang, parkeren, aanwezigheidslijst), wat mee moet en de deelnemers. Met de knoppen Navigeer, Toon QR, Toon lijst, Open map en een voorstel om iemand om de lijst te vragen. Het dagplan op de server ([VND-23](../je-dag-en-moment/vnd-23-het-dagplan.md)) en de voorbereidingscheck ([VND-32](../dag-logistiek/vnd-32-de-voorbereidingscheck.md)) leveren de gegevens; deze functionaliteit maakt er de zinnen en knoppen van in de browser. Het tonen op het startscherm staat in [CMD-34](../../../command/functionaliteiten/startscherm/cmd-34-het-dagplan-en-de-voorbereiding-op-locatie.md).
- **Stand in v1:** aan (`jedag.js:194-321`). `[gecontroleerd]`
- **Wie:** wie het startscherm of Je dag opent; de bronnen keuren zelf.
- **Schermen:** de opening per moment ([VND-62](vnd-62-de-opening-per-moment.md); `jedag.js:403-404`, `jedag.js:577-581`); Niet vergeten op Je dag (`app.js:3684`). Toon QR en Toon lijst openen `#qr` ([VND-34](../dag-logistiek/vnd-34-de-qr-voor-toegang-of-parkeren.md), [VND-35](../dag-logistiek/vnd-35-de-deelnemerslijst.md)).
- **Routes, functie of taak:** `dagPlan` (`jedag.js:280-321`), `locatieRegels` (`jedag.js:256-279`), `qrKnoppen` (`jedag.js:209-218`), `deelnemersRegel` (`jedag.js:219-221`), `afgelopen` (`jedag.js:222-236`), `vertrekVan` (`jedag.js:207-208`); geen eigen route.
- **Regels:**
  - In de opening alleen op een kantoor-, klant- of trainingsdag, in de ochtend, na het sporten of in de gewone stand vóór 12:00 als er nog geen zakelijke afspraak begon (`jedag.js:400-403`).
  - Geen plan als er na nu geen zakelijke afspraak, training, sales of werkblok meer staat (`jedag.js:281-282`).
  - Eerst klein werk: de werkblokken vóór de eerste zakelijke afspraak, met wie erachter zit (de naam uit Open, zonder rol) (`jedag.js:284-287`).
  - Een reisblok alleen met een vaste titel ("Naar kantoor 10:30."); lunch en andere reisblokken vallen weg (`jedag.js:292-294`).
  - Privé, sport en een eigen afspraak nooit met titel; na het laatste werk alleen "Daarna privé." of, als er meer dan een uur tussen zit, "Vanaf HH:MM privé."; op dezelfde tijd één regel (`jedag.js:200`, `jedag.js:295-307`).
  - Een afspraak: de tijd (met eindtijd bij een check of training), de titel en "(call)"; zonder check het vertrek op de regel (`jedag.js:308-312`).
  - Context: hooguit twee rijen van Open die over deze call gaan, met wie en een link naar het gesprek, anders de eerste regel van de klantbriefing (`jedag.js:313-317`).
  - Het vertrek komt uit de tijd zelf, niet uit de tekst van `/api/dag`: "vertrek nu" als de tijd voorbij is; file vanaf 5 minuten (`jedag.js:207-208`).
  - Op locatie: reistijd en vertrek uiterlijk met een marge (standaard 15 minuten); zonder reistijd het vertrek uit het reisblok of "reistijd niet berekend"; zonder plek "Geen plek in de agenda, dus geen reistijd." (`jedag.js:259-266`). De bron van de plek staat erbij: de mail met afzender en datum, een eerdere rit of het klantadres (`jedag.js:206`, `jedag.js:259`).
  - Krap of botst: een andere zakelijke afspraak loopt dan nog, of eindigt minder dan 15 minuten vóór uiterlijk vertrek (`jedag.js:262-264`).
  - Geregelde punten als regel; wat ontbreekt als "Niet gevonden: …" met de vraag of iemand om de aanwezigheidslijst gevraagd moet worden; een hint uit een mail als regel (`jedag.js:267-271`).
  - Navigeer alleen voor vandaag en alleen met een link van de server (alleen de bestemming, nooit het vertrekadres, nooit privé) (`jedag.js:272-273`).
  - Toon QR toegang en Toon QR parkeren alleen bij een geregeld punt met een id en alleen voor vandaag; Toon lijst toont het schema als plaatje of als tekst; Open map alleen met een `https`-link (`jedag.js:209-218`, `jedag.js:274`).
  - De knop "Ja, vraag … (concept)" bij een voorstel van de check (`jedag.js:275`).
  - Deelnemers: een ingeklapte regel bij een training; de namen haalt de app pas op zijn scherm, nooit via `/api/dag` of het model (`jedag.js:219-221`, `jedag.js:268`).
  - Mee: wat in een reisblok kort vóór de afspraak staat (`jedag.js:276-277`).
  - De afspraak van eerder vandaag: de naam (klant uit de check, anders de titel), de QR's, de lijst en of de parkeerreservering nog loopt (de uitrijtijd uit de check; zonder tijd: vandaag) (`jedag.js:222-236`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets-moment.mjs:366-921` (het dagplan en de voorbereidingscheck; draait mee met `vandaag/toets.mjs:1583`).
- **Zekerheid:** `[gecontroleerd]`; `jedag.js` is op 21 december 2026 helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ZAKELIJK`, `PUNT`, `kaal`, `zin`, `kortDag`, `BRON`, `vertrekVan` | `jedag.js:202-208` |
| `qrKnoppen`, `deelnemersRegel`, `afgelopen` | `jedag.js:212-236` |
| `locatieRegels`, `dagPlan` | `jedag.js:257-321` |

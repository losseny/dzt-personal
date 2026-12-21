# KTH-13 Een leveranciersofferte herkennen

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem herkent met vaste regels, zonder model, dat een leverancier met prijzen antwoordt op een aanvraag die DZT zelf stuurde.
- **Stand in v1:** de herkenning draait alleen met de flag `kantoor.offerte` (`kantoor/motor.mjs:1122`), beginwaarde `false` (`migraties/507-kantoor-offerte.sql:8`). De stand in productie is `[onbekend]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `zoekOffertesBinnen` (`kantoor/offerte-binnen.mjs:50-65`) en `herken` (`kantoor/offerte-binnen.mjs:31-41`), aangeroepen in `meldRonde` (`kantoor/motor.mjs:1123`).
- **Regels:**
  - Alleen gesprekken met een inkomend, niet gewist bericht in de laatste twee dagen (`dagen = 2`, `kantoor/offerte-binnen.mjs:50`, `kantoor/offerte-binnen.mjs:53-54`).
  - Alleen een gesprek dat gewogen is en niet privé (`mail_weging.prive = false`); geen weging is geen melding. Een eerdere zakelijke weging van hetzelfde gesprek telt (`kantoor/offerte-binnen.mjs:45-52`).
  - Het eerste echte bericht komt van een eigen adres; het eigen domein staat vast in de code (`EIGEN`, `kantoor/offerte-binnen.mjs:21`, `kantoor/offerte-binnen.mjs:35`).
  - Het onderwerp (zonder Re, Fw, Fwd of Aw) noemt een aanvraag: RFQ, RFI, offerteaanvraag, prijsaanvraag, prijsopgave, quote request en varianten (`AANVRAAG`, `kantoor/offerte-binnen.mjs:18`, `kantoor/offerte-binnen.mjs:36`, `kantoor/offerte-binnen.mjs:59`).
  - Het nieuwste bericht is inkomend en niet van een eigen adres (`kantoor/offerte-binnen.mjs:37-38`).
  - Het eigen deel van dat bericht (vóór het eerste citaat) noemt een bedrag met euro ervoor of erachter (`BEDRAG`, `eigenDeel`, `kantoor/offerte-binnen.mjs:20`, `kantoor/offerte-binnen.mjs:28`, `kantoor/offerte-binnen.mjs:39`).
  - Teruggegeven: gesprek, versie (`content_version`), onderwerp en de naam of het adres van de laatste externe afzender (`kantoor/offerte-binnen.mjs:61-62`).
- **Gegevens:** leest `mail_threads`, `mail_weging`, `mail_messages`.
- **Toets:** `kantoor/toets-offerte.mjs:12-27` (regels), `kantoor/toets-offerte.mjs:71-115` (tegen de database, ook het privé-gesprek).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herken`, `zoekOffertesBinnen` | `kantoor/offerte-binnen.mjs:31`, `kantoor/offerte-binnen.mjs:50` |
| `AANVRAAG`, `BEDRAG`, `EIGEN`, `CITAAT` | `kantoor/offerte-binnen.mjs:18-22` |

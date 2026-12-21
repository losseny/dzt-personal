# ACH-06 De stand bewaren en na een herstart teruglezen

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de stand van alle taken staat in één rij van de tabel `instelling` (sleutel `achtergrond`). Het register schrijft die rij hooguit eens per minuut en leest hem bij de start terug.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; lezen bij de start (`achtergrond.mjs:139-140`), `bewaar()` (`achtergrond.mjs:214-225`) op een eigen timer van `60e3` (`achtergrond.mjs:226`) en bij het afsluiten van de server (`server.mjs:1787`).
- **Regels:**
  - Bij de start krijgt elke teruggelezen taak `bezig` leeg; mislukt het lezen, dan begint het register leeg (`achtergrond.mjs:139-140`).
  - `bewaar` doet niets als er sinds de vorige keer niets veranderde (`achtergrond.mjs:215`).
  - Een taak die niet is aangemeld en waarvan de laatste poging niet binnen 30 dagen ligt, gaat uit de stand (`achtergrond.mjs:217-218`).
  - Het schrijven is één `INSERT ... ON CONFLICT (sleutel) DO UPDATE` met alle taken als één JSON-object (`achtergrond.mjs:219-220`).
  - Mislukt het schrijven, dan blijft de stand als gewijzigd staan en komt de code één keer per soort fout in het log onder de naam `achtergrond-bewaar` (`achtergrond.mjs:220-224`).
  - De timer van het bewaren loopt niet via `elke` en staat dus niet in de lijst van taken (`achtergrond.mjs:226`).
- **Gegevens:** leest en schrijft `instelling` (sleutel `achtergrond`).
- **Toets:** `achtergrond.mjs:286-287`, `achtergrond.mjs:454-457`, `toets.mjs:310-318`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Teruglezen bij de start | `achtergrond.mjs:139-140` |
| `bewaar` | `achtergrond.mjs:214` |
| Bewaren bij het afsluiten | `server.mjs:1787` |

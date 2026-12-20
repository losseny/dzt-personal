# TPO-13 Bouwpoort: geen nieuwe vaste datum in een toets

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de bouwpoort telt per toetsbestand de vaste datums (zoals `2026-12-24`) en keurt af als een bestand er meer heeft dan in de nulmeting staat.
- **Stand in v1:** aan (`package.json:17`).
- **Wie:** wie de keten of `node bouwpoort.mjs` draait.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de functie `datums` (`bouwpoort.mjs:37-46`) en het scriptdeel (`bouwpoort.mjs:67-69`, `bouwpoort.mjs:76-79`).
- **Regels:**
  - Een vaste datum is tekst die past op `20\d\d-[01]\d-[0-3]\d` zonder cijfer ervoor of erna (`bouwpoort.mjs:16`).
  - Een regel waarin `klok-ok` staat, telt niet mee (`bouwpoort.mjs:41`). Op het meetpunt staat `klok-ok` in geen enkel `.mjs`- of `.js`-bestand buiten `bouwpoort.mjs` (eigen zoekactie op 20 december 2026).
  - Toetsbestanden zijn de `.mjs`-bestanden die `git ls-files --cached --others --exclude-standard` geeft, met `toets` in het pad (hoofdletters maken niet uit), buiten `node_modules` en zonder `bouwpoort.mjs` zelf (`bouwpoort.mjs:67-68`). Nieuwe bestanden die nog niet zijn gecommit tellen dus mee.
  - Per bestand wordt het aantal vergeleken met het getal in `bouwpoort.json` onder `datums`; een bestand dat daar niet staat, mag er nul hebben (`bouwpoort.mjs:77`).
  - Is het aantal hoger, dan is dat een fout met de aanwijzing de datum relatief te maken of `klok-ok: <waarom>` op de regel te zetten. De melding noemt hooguit vijf datums: de rijen vanaf de positie van de nulmeting in de volgorde van het bestand (`bouwpoort.mjs:78`).
  - De nulmeting op het meetpunt: 115 bestanden met samen 3815 vaste datums (eigen telling van `bouwpoort.json:3-119`).
  - De vergelijking gaat op het aantal per bestand, niet op welke datums het zijn.
- **Gegevens:** leest `bouwpoort.json` en de toetsbestanden; voert `git ls-files` uit.
- **Toets:** de zelftoets in het bestand (`bouwpoort.mjs:55-56`).
- **Zekerheid:** `[gecontroleerd]`. Niet uitgevoerd: of de telling op het meetpunt gelijk is aan de nulmeting is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `DATUM` | `bouwpoort.mjs:16` |
| `datums` | `bouwpoort.mjs:37-46` |
| De lijst toetsbestanden | `bouwpoort.mjs:67-68` |
| De vergelijking met de nulmeting | `bouwpoort.mjs:76-79` |
| De nulmeting | `bouwpoort.json:3-119` |

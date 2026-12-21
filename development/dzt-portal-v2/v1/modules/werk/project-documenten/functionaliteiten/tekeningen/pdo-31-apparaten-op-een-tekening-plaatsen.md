# PDO-31 Apparaten op een tekening plaatsen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** apparaten van het project als stip op een tekening zetten, verplaatsen of eraf halen; ook naam en dek van de tekening wijzigen.
- **Stand in v1:** aan (`werk/projectdoc.mjs:556-586`). `[gecontroleerd]`.
- **Wie:** het team en de partner van het project (`werk/projectdoc.mjs:559`, `server.mjs:343`).
- **Schermen:** Werk `#doc/<project>/live`, een tekening: Apparaten plaatsen, een apparaat kiezen en op de tekening tikken; een tik op een stip haalt hem weg met Ongedaan (`werk/scherm.js:2973-3001`).
- **Routes, functie of taak:** `PUT /api/projectdoctekening/:id` met `naam`, `dek`, `pins` (alles vervangen), `zet` (één stip) of `weg` (één stip eraf) (`werk/projectdoc.mjs:557`).
- **Regels:** x en y tussen 0 en 1 als fractie van breedte en hoogte (`werk/projectdoc.mjs:565-566`, `werk/projectdoc.mjs:577`); hooguit `MAX_PINS` (400) (`werk/projectdoc.mjs:23`, `werk/projectdoc.mjs:564`, `werk/projectdoc.mjs:579`); elk apparaat hooguit één keer per tekening (`werk/projectdoc.mjs:568`); alleen apparaten van dit project (`werk/projectdoc.mjs:569-570`, `werk/projectdoc.mjs:578`). Het scherm stuurt per tik `zet` of `weg` en bewaart op volgorde (`werk/scherm.js:2979-2980`, `werk/scherm.js:2990`). Geen `row_version`. Audit `projectdoc.tekeningwijzig` (`werk/projectdoc.mjs:584`).
- **Gegevens:** schrijft `projectdoc_tekening`, `projectdoc_pin`; leest `projectdoc`.
- **Toets:** `werk/toets-projectdoc.mjs:364`, `werk/toets-projectdoc.mjs:379`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/projectdoctekening/:id'`, `MAX_PINS`, `blad` in `docLive` | `werk/projectdoc.mjs:557`, `werk/projectdoc.mjs:23`, `werk/scherm.js:2973` |

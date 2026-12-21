# WSC-23 Een ander account of een account op slot op het toestel

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** meldt iemand anders zich op hetzelfde toestel aan, dan gaan de kopieën van de vorige weg en blijft zijn wachtrij van hem: die gaat nooit onder het nieuwe account weg. Een account zonder toegang wist de kopieën van het toestel.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen.
- **Schermen:** de balk "Er is een ander account aangemeld: herlaad" en de melding op Wacht op verbinding (`werk/scherm.js:113-114`, `werk/scherm.js:180`); bij een account op slot "Versturen lukt niet: <reden>" (`werk/scherm.js:121`, `werk/scherm.js:179`).
- **Routes, functie of taak:** `OFFLINE.begin` (`werk/offline.js:177-196`), `wieNu` (`werk/offline.js:342-350`), `speel` (`werk/offline.js:372-373`), `dztOffline.opSlot` (`werk/scherm.js:102`, `dzt-schil.js:357-360`).
- **Regels:**
  - Bij een start met verbinding vergelijkt `begin` het account met het bewaarde `#wie`; is het anders, dan gaan `kopie`, `beeld` en `project` leeg; `uit` blijft (`werk/offline.js:180-182`).
  - De ronde verstuurt alleen items van het account dat nu volgens de server is aangemeld (`werk/offline.js:85`, `werk/offline.js:373`); de server weigert een ander account met 409 (`server.mjs:1142-1145`).
  - Een 403 met JSON op `/api/ik` (geen actief account meer) roept `dztOffline.opSlot`, dat `/opslot.js` laadt (`werk/scherm.js:101-102`, `dzt-schil.js:357-360`); volgens het commentaar gaan dan alle kopieën van het toestel weg en blijft wat wacht (`dzt-schil.js:355-356`) `[alleen documentatie]`: `opslot.js` is niet gelezen.
  - Een 403 met JSON in de ronde is een echte reden (account op slot) en geen aanmelding (`werk/offline.js:77-78`, `werk/offline.js:348`).
- **Gegevens:** IndexedDB `project` (rij `#wie`).
- **Toets:** `werk/toets-offline.mjs:72-80`, `werk/toets-offline.mjs:173-176`.
- **Zekerheid:** `[gecontroleerd]`, behalve `opslot.js`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `begin`, `vorigeWie` | `werk/offline.js:177`, `werk/offline.js:444` |
| `opSlot` | `dzt-schil.js:357` |

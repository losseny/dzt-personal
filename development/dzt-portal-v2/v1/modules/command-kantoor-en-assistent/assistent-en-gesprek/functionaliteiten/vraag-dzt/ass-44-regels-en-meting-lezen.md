# ASS-44 Regels en meting lezen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar en de techlead lezen de regels van Vraag DZT (Snelantwoord en Beslisboom) met hun stand en tellingen; daarnaast de meting per laag over de laatste 30 dagen. De vragen zonder antwoord of met een duim omlaag ziet alleen de eigenaar. Een commando op de pc geeft dezelfde meting.
- **Stand in v1:** aan; geen scherm gevonden dat deze route aanroept (gezocht in de `.js`-bestanden van de repo). `[gecontroleerd]`.
- **Wie:** de eigenaar of de techlead, nooit het agent-account (`regelBaas`, `vraagdzt/vraag.mjs:61`, `vraagdzt/vraag.mjs:163`); de open vragen alleen de eigenaar (`vraagdzt/vraag.mjs:172-173`). Dit staat los van de instelling `vraagdzt`.
- **Schermen:** geen scherm (alleen API en het commando).
- **Routes, functie of taak:** `GET /api/vraagdztregels` (`vraagdzt/vraag.mjs:162-176`); `node vraagdzt/vraag.mjs meting` (`vraagdzt/vraag.mjs:243-246`).
- **Regels:**
  - Per regel: id, titel, soort, status, `regel_aan`, hoe vaak hij de laatste 30 dagen in de schaduw zou vuren en als treffer meekwam; daarbij het aantal duimen omlaag (`vraagdzt/vraag.mjs:165-169`).
  - Meting per laag: aantal, duimen op en neer, aantal naar de AI en de gemiddelde duur (`vraagdzt/vraag.mjs:170-171`).
  - Open vragen: laag `geen` of duim omlaag, met de naam van de vrager, hooguit 20 (`vraagdzt/vraag.mjs:172-173`).
- **Gegevens:** leest `kennis_item`, `vraagdzt_vraag`, `gebruiker`.
- **Toets:** `vraagdzt/toets.mjs:97-108` (de techlead leest regels, geen vragen van collega's), `vraagdzt/toets.mjs:145` (het team niet).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/vraagdztregels'`, `regelBaas` | `vraagdzt/vraag.mjs:162`, `vraagdzt/vraag.mjs:61` |

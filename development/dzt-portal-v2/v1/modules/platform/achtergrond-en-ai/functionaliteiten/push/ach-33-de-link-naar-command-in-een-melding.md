# ACH-33 De link naar Command in een melding

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een melding die naar een scherm van Command wijst, krijgt het volledige adres van Command in het portaal in plaats van een kort pad.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm; de link opent Command op de host van het portaal.
- **Routes, functie of taak:** geen route; `commandLink(pad)` (`push.mjs:23`) en `COMMAND_URL` (`push.mjs:22`). Aanroepen: `push.mjs:156`, `notitie-dossier.mjs:245`, `groei/rapport.mjs:242`, `locatie/herinnering.mjs:57`, `mail/stil.mjs:188`, `mail/notion-todo.mjs:46`, `meldingen/bundel.mjs:94`, `meldingen/bundel.mjs:96`, `meldingen/bundel.mjs:163-164`, `meldingen/bundel.mjs:228`, `kantoor/motor.mjs:1153`, `kantoor/motor.mjs:1168`.
- **Regels:**
  - Het adres is vast: de host van het portaal met het pad `/command` (`push.mjs:22`).
  - Een schuine streep vlak voor `#` of aan het eind van het pad valt weg: `/#vandaag` wordt `/command#vandaag` (`push.mjs:23`, commentaar `push.mjs:20-21`).
  - `mail/notion-todo.mjs:46` gebruikt de link in een tekst, niet in een melding.
- **Gegevens:** geen.
- **Toets:** geen eigen toets gevonden in de gelezen delen.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `commandLink`, `COMMAND_URL` | `push.mjs:23`, `push.mjs:22` |

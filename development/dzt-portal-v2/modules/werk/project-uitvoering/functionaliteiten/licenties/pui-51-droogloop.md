# PUI-51 De droogloop van de licentieronde

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een commando leest alle agreements uit de mail en toont per regel wat de ronde zou koppelen en of een inkoopregel naar binnen zou gaan, zonder te schrijven.
- **Stand in v1:** aan, als commando `node licentie/licentie.mjs droog` (`licentie/licentie.mjs:394`). `[gecontroleerd]`.
- **Wie:** wie het commando draait op een machine met de database.
- **Schermen:** geen; uitvoer op de console.
- **Routes, functie of taak:** het blok `licentie/licentie.mjs:394-423`.
- **Regels:**
  - De Gmail van een vast account; het e-mailadres staat hard in de code (adres niet overgenomen, `licentie/licentie.mjs:400`).
  - Alleen de zoekvraag van het agreement, niet de quote (`licentie/licentie.mjs:402`).
  - Schrijft niets; per SLC met meer versies een regel welke actueel wordt (`licentie/licentie.mjs:420`).
  - De uitvoer bevat klant- en projectnamen en de licentiehouder (`licentie/licentie.mjs:417`).
- **Gegevens:** leest `gebruiker`, `klant`, `project`, `projectstap`, `projectdoc`, `offerte`; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het commando `droog` | `licentie/licentie.mjs:394` |

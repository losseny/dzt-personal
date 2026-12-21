# RNK-09 De stand lezen

**Module:** [Rinkel](../rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het script toont de sleutels (id, label, ingetrokken of niet) en hoeveel herkende gesprekken en inboxregels er de laatste 24 uur
  waren. Nummers worden niet getoond.
- **Stand in v1:** aan; `npm run rinkel -- stand` of zonder argument (`scripts/rinkel.mjs:2`, `scripts/rinkel.mjs:12`).
- **Wie:** als bij RNK-07.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `scripts/rinkel.mjs:28-32`.
- **Regels:**
  - Sleutels op volgorde van id; een ingetrokken sleutel krijgt "(ingetrokken)" (`scripts/rinkel.mjs:28`, `scripts/rinkel.mjs:31`).
  - Telling van `rinkel_gesprek` met `gemaakt` in de laatste dag (`scripts/rinkel.mjs:29`) en van `inbox` met soort `beller` in de laatste
    dag (`scripts/rinkel.mjs:30`).
  - Onbekende argumenten: een gebruiksregel en exitcode 1 (`scripts/rinkel.mjs:14`).
- **Gegevens:** leest `rinkel_sleutel`, `rinkel_gesprek`, `inbox`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stand` | `scripts/rinkel.mjs:28` |

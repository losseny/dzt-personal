# RNK-08 Een sleutel intrekken

**Module:** [Rinkel](../rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server zet een beheerder met het script een sleutel op niet actief. Daarna weigert de webhook die sleutel.
- **Stand in v1:** aan; alleen met `npm run rinkel -- sleutel intrekken <id>` (`scripts/rinkel.mjs:4`).
- **Wie:** als bij RNK-07.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `scripts/rinkel.mjs:24-27`.
- **Regels:**
  - Het id is 1 tot en met 9 cijfers (`scripts/rinkel.mjs:13`).
  - `actief = false`; de rij blijft staan (`scripts/rinkel.mjs:25`). Er is geen opdracht om een sleutel weer actief te maken of te wissen
    (`scripts/rinkel.mjs:12-13`).
  - Bestaat het id niet, dan de melding "Geen sleutel" en exitcode 1 (`scripts/rinkel.mjs:26`).
  - De webhook accepteert alleen sleutels met `actief` (`rinkel/routes.mjs:26`).
  - Daarna de stand (RNK-09) (`scripts/rinkel.mjs:28-32`).
- **Gegevens:** schrijft `rinkel_sleutel`.
- **Toets:** geen toets van het script gevonden; een ingetrokken sleutel wordt geweigerd in `rinkel/toets.mjs:38`, `rinkel/toets.mjs:47`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sleutel intrekken` | `scripts/rinkel.mjs:24` |

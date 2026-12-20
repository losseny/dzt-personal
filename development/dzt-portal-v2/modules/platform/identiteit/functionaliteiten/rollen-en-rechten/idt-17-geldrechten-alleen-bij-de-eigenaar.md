# IDT-17 Geldrechten alleen bij het account van de eigenaar

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** rechten die met `geld.`, `bank.`, `factuur.` of `tarief.` beginnen blijven alleen bij het account van de eigenaar, ook als de rol van een ander ze geeft.
- **Stand in v1:** aan (`server.mjs:524`).
- **Wie:** geldt voor elk account behalve dat van de eigenaar.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; het filter in `gebruiker` (`server.mjs:524`) met `GELD_RECHT` (`server.mjs:322`).
- **Regels:** Het filter kijkt naar het e-mailadres van het account tegen `EIGENAAR` (`server.mjs:316`, namen niet overgenomen; `server.mjs:524`). Het filter staat na `rechtenNa` (`server.mjs:524`). Voor het agent-account gelden de vaste rechten uit de code, waar geen geldrecht tussen staat (`server.mjs:377`).
- **Gegevens:** leest `rol_permissie`, `gebruiker`.
- **Toets:** `toets.mjs:24` importeert `GELD_RECHT`; het blok dat het toetst is niet opgezocht.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GELD_RECHT` | `server.mjs:322` |
| Het filter | `server.mjs:524` |

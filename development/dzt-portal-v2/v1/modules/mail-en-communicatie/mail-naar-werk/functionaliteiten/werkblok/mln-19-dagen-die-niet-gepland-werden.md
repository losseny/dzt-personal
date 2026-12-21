# MLN-19 Dagen die niet gepland werden

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een dag waarop de reistijd niet te berekenen was, plant het systeem niet; het legt de dag en de reden vast zodat de gebruiker het ziet.
- **Stand in v1:** aan, als onderdeel van de ronde (MLN-16), ook in de schaduw (`mail/planblok.mjs:354-361`). `[gecontroleerd]`.
- **Wie:** de persoon zelf (per gebruiker-id).
- **Schermen:** de werklijst, als `dichteDagen` (`mail/werklijst.mjs:373`).
- **Routes, functie of taak:** het vastleggen in `planblokRonde` (`mail/planblok.mjs:354-361`, `mail/planblok.mjs:431-432`); `planblokDagen` (`mail/planblok.mjs:572-575`).
- **Regels:**
  - Alleen dichte dagen die niet om vrij, klant, training of reis dicht zijn (`mail/planblok.mjs:52`, `mail/planblok.mjs:355`). De code is bijvoorbeeld `geen_reistijd`, `geen_vertrekadres`, `routes_op` of `geen_routesleutel` (`mail/planblok.mjs:239-253`).
  - Een dag die weer open is, valt weg; wie niet verwerkt is of geen zaken meer heeft, houdt geen oude rij (`mail/planblok.mjs:361`, `mail/planblok.mjs:431-432`).
  - `planblokDagen` geeft alleen dagen vanaf vandaag in Amsterdam (`mail/planblok.mjs:573`).
- **Gegevens:** schrijft en leest `mail_planblok_dag`.
- **Toets:** `mail/toets.mjs:2305` (import van `planblokDagen`) en volgende regels.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `planblokDagen` | `mail/planblok.mjs:572` |
| Het vastleggen | `mail/planblok.mjs:354` |

# CMD-17 Persoonlijk: weergave, onderweg en agenda

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het tabblad Persoonlijk: de mailinstellingen (als je mail gebruikt), de weergave (Automatisch, Licht, Donker), voor de
  eigenaar Onderweg (Flitsmeister starten bij vertrek en het aantal Routes-vragen van vandaag) en de koppeling met de eigen agenda.
- **Stand in v1:** aan.
- **Wie:** iedereen; Onderweg alleen de eigenaar (`app.js:3156`); Agenda met `uur.eigen` (`app.js:3152`); Mail met `mail.gebruiken`
  (`app.js:3150`).
- **Schermen:** `#instellingen/persoonlijk` (`persoonlijkTab`, `app.js:3149-3171`).
- **Routes, functie of taak:** `GET /api/agendakoppeling` (module uren); `GET /api/routesteller` (module vandaag-en-dag); de
  mailinstellingen via `toonMailInstellingen` (module mail-kern).
- **Regels:**
  - De weergave zet `localStorage` `dzt-thema`; Automatisch haalt de sleutel weg (`app.js:3164-3168`); zie
    [CMD-10](../opbouw-en-navigatie/cmd-10-licht-en-donker.md).
  - Flitsmeister staat per toestel in `localStorage` `dzt-flits` (`app.js:3158`, `app.js:7030-7033`); zie
    [CMD-41](../startscherm/cmd-41-flitsmeister-bij-vertrek.md).
  - Van de routesteller toont het scherm alleen het getal (`app.js:3160`); `/api/routesteller` komt niet in de lokale kopie
    (`app.js:7043`).
- **Gegevens:** `localStorage` `dzt-thema`, `dzt-flits`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `persoonlijkTab` | `app.js:3149-3171` |
| `flitsAan` | `app.js:7030-7033` |

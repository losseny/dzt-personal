# KPO-49 Wie de webofferte ziet

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per verzoek bepaalt de server wat de lezer mag: de eigenaar alles; een aangewezen meekijker ook het concept; het team de democlant en de klant van zijn eigen lopende project, alleen lezen; de klant alleen uitgegeven versies van zijn eigen klant of van een eindklant; een linkgast alleen die ene offerte.
- **Stand in v1:** aan; klant en team achter de flag `klantportaal` (`webofferte/webofferte.mjs:332`).
- **Wie:** zie Wat.
- **Schermen:** zie KPO-48.
- **Routes, functie of taak:** `bundel` (`webofferte/webofferte.mjs:319-346`).
- **Regels:** een linkgast alleen bij zijn eigen offerte en alleen met een uitgegeven versie (`webofferte/webofferte.mjs:327`). De eigenaar alles, ook concept (`webofferte/webofferte.mjs:328`). De meekijker: in `offerte_meekijker` en een actief teamlid; ook concept (`webofferte/webofferte.mjs:330-331`). Anders bestaat een concept niet (`webofferte/webofferte.mjs:333`). Het team: `werk.gebruiken`, niet de rollen partner, stagiair, kantoorscherm of marketing; de klant is demo of het teamlid leidt een lopend project van die klant (`webofferte/webofferte.mjs:336-340`). De klant: `klant_toegang` op die klant of op zijn integrator (`webofferte/webofferte.mjs:343-345`). Anders 404 (`webofferte/webofferte.mjs:325`, `webofferte/webofferte.mjs:339`, `webofferte/webofferte.mjs:344`). Interne opmerkingen ziet alleen wie geen klant en geen gast is (`webofferte/webofferte.mjs:487-488`). Een besluit of opmerking als klant vraagt de rol `klant`, een gast of een meekijker (alleen opmerking) (`webofferte/webofferte.mjs:371`).
- **Gegevens:** leest `offerte_web`, `offerte_meekijker`, `gebruiker`, `klant`, `project`, `klant_toegang`.
- **Toets:** `webofferte/toets.mjs:106`, `:109`, `:131`, `:245`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bundel`, `schrijf`, `TEAM_SQL` | `webofferte/webofferte.mjs:319`, `:365`, `:146` |

# KPO-50 Opmerkingen op de webpagina

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de pagina plaatst de lezer per sectie een opmerking met zijn naam. Een opmerking van de klant of een linkgast komt als notitie bij het ticket van die versie; een opmerking van een aangewezen meekijker is intern.
- **Stand in v1:** aan (zie KPO-48 voor de flag).
- **Wie:** rol `klant`, een linkgast of een aangewezen meekijker (`webofferte/webofferte.mjs:371`, `webofferte/webofferte.mjs:407`).
- **Schermen:** de pagina zelf, uit de bundel (bijvoorbeeld `webofferte/sjabloon.mjs:54-57`).
- **Routes, functie of taak:** `POST` en `GET .../api/comments` (`webofferte/webofferte.mjs:476-488`); `opmerking` (`webofferte/webofferte.mjs:386-408`).
- **Regels:** sectie en naam 1 tot 200 tekens, tekst 1 tot 4000 (`webofferte/webofferte.mjs:387-390`). Body hooguit 64 kB (`webofferte/webofferte.mjs:479`). De klant alleen op een versie op uitgegeven of akkoord (`webofferte/webofferte.mjs:400`). Hooguit 50 per account per dag, voor een gast per link (`webofferte/webofferte.mjs:31`, `webofferte/webofferte.mjs:379-384`). Een meekijker: `intern = true`, ook op een concept, zonder ticket (`webofferte/webofferte.mjs:392-398`). Append-only (`migraties/1232-webofferte.sql:75-76`). Audit `webofferte.opmerking` of `webofferte.opmerking.intern` (`webofferte/webofferte.mjs:397`, `webofferte/webofferte.mjs:405`). GET geeft de opmerkingen met de antwoorden van DZT (`reply_to`, `from_dzt`) (`webofferte/webofferte.mjs:487-488`).
- **Gegevens:** schrijft `offerte_web_opmerking`, `werkitem`, `werkbericht`, `audit_event`.
- **Toets:** `webofferte/toets.mjs:152`, `webofferte/toets.mjs:109`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `opmerking`, `tel`, `MAX_OPMERKINGEN_PER_DAG` | `webofferte/webofferte.mjs:386`, `:379`, `:31` |

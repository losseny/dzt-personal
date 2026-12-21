# PRJ-56 Engineering: kabellijst en tekeningen (rekenkern)

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** pure functies zonder route: een xlsx lezen (ook een tabblad op naam), de kabellijst, de lijst "products per location" en de patchpoorten uit de rijen halen, kabels keuren uit het scherm (volgend kabelnummer, eerste vrije poort), een kabellijst terugschrijven als xlsx en per rack een rackschema en single line plus een controleblad als HTML voor een PDF (A3 liggend). Geen AI.
- **Stand in v1:** aan; geen vlag in dit bestand. De routes en het scherm horen bij Project-documenten (`werk/projectdoc.mjs:11`, `werk/scherm.js:2689`).
- **Wie:** bepaald door de routes die het gebruiken.
- **Schermen:** geen in deze module; `#doc/<id>/engineering` (`werk/scherm.js:4995`, `werk/scherm.js:5005`).
- **Routes, functie of taak:** `leesXlsx` (`werk/engineering.mjs:24-64`), `kabelsUitRijen` (`werk/engineering.mjs:84-93`), `productenUitRijen` (`werk/engineering.mjs:95-101`), `poortenUitRijen` (`werk/engineering.mjs:107-117`), `keurKabel` (`werk/engineering.mjs:194-237`), `kabellijstXlsx` en `maakXlsx` (`werk/engineering.mjs:241-274`), `koppel` (`werk/engineering.mjs:283-295`), `controle` (`werk/engineering.mjs:299-327`), `engineeringHtml` (`werk/engineering.mjs:427-454`).
- **Regels:** een xlsx hooguit `MAX_XLSX` = 1.500.000 bytes en een uitgepakt deel hooguit 30.000.000 (`werk/engineering.mjs:17`, `werk/engineering.mjs:39`); een kabelnummer volgt `REF` (`werk/engineering.mjs:68`); een poort 1 tot 96, een slot 1 tot 60 (`werk/engineering.mjs:89`, `werk/engineering.mjs:228-233`); een bezette poort geeft 409 (`werk/engineering.mjs:231`). Ook gebruikt door Scope en Voortgang voor `leesXlsx` (`scope/scope.mjs:14`, `voortgang/routes.mjs:19`).
- **Gegevens:** leest via `KABEL_SELECT` `projectdoc_kabel` en `projectdoc` (`werk/engineering.mjs:135-139`); schrijft zelf niets.
- **Toets:** `werk/toets-projectdoc.mjs:137`, `werk/toets-projectdoc.mjs:200`, `werk/toets-projectdoc.mjs:228`; `voortgang/toets.mjs:8`.
- **Zekerheid:** `[gecontroleerd]`; dit bestand hoort inhoudelijk bij Project-documenten (zie [open vragen](../../open-vragen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesXlsx`, `keurKabel`, `engineeringHtml`, `controle` | `werk/engineering.mjs:24`, `werk/engineering.mjs:194`, `werk/engineering.mjs:427`, `werk/engineering.mjs:299` |

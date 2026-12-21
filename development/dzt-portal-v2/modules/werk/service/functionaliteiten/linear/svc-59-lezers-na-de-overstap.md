# SVC-59 Lezers na de overstap

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** functies die tickets uit `werkitem` lezen in dezelfde vorm als de oude Linear-lezing, zodat andere schermen (Open, Je dag, het dagplan, het teamoverzicht, Wie doet het, de urenvoorstellen, het Kantoor) na de overstap de echte stand tonen. Met de schakelaar uit blijft het oude lezen.
- **Stand in v1:** volgt `werk.schrijver` (`werk/lezers.mjs:17`, `werk/lezers.mjs:107-108`). `[gecontroleerd]`.
- **Wie:** de aanroeper beslist.
- **Schermen:** geen in deze module.
- **Routes, functie of taak:** `serviceLezer`, `toegewezenLezer` (`werk/lezers.mjs:107-108`, gebruikt in `server.mjs:585-587`); `leesServiceWerk` (`werk/lezers.mjs:60-63`), `leesToegewezenWerk` (`werk/lezers.mjs:69-77`), `klaarWerk` (`werk/lezers.mjs:80-85`), `eigenWerk` (`werk/lezers.mjs:88-92`), `zoekWerk` (`werk/lezers.mjs:95-101`), `doorgezetWerk` (`werk/lezers.mjs:114-127`), `alsIssue` (`werk/lezers.mjs:44-57`).
- **Regels:** een item houdt zijn Linear-id als id; een item uit het portaal heet naar zijn werkitem-id (`werk/lezers.mjs:8-9`, `werk/lezers.mjs:51`). De link wordt het ticket in Service (`werk/lezers.mjs:16`, `werk/lezers.mjs:51`). Per item de laatste 50 gebeurtenissen en 50 berichten (`werk/lezers.mjs:25-35`). Intern = gemaakt door een DZT-account en niet uit mail of Neryx (`werk/lezers.mjs:45`). Wie doet het leest het werk van een vaste lijst collega's uit `kantoor/linear.mjs` (`werk/lezers.mjs:66-77`, namen niet overgenomen). `zoekWerk` zonder sleutel en zonder woord geeft niets (`werk/lezers.mjs:96`).
- **Gegevens:** leest `werkitem`, `werkbericht`, `gebruiker`, `project`, `werk_linear_project`, `werk_alias`, `projectstap`.
- **Toets:** `werk/toets-lezers.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `alsIssue`, `ITEMS`, `portaalLeest` | `werk/lezers.mjs:44`, `werk/lezers.mjs:27`, `werk/lezers.mjs:17` |
| `serviceLezer`, `toegewezenLezer` | `werk/lezers.mjs:107-108` |

# VND-49 Klaargezet op Home

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** PDF's die Claude op verzoek in een vaste map zet, staan op de Home van de eigenaar als link en openen in de browser. Weghalen = het bestand uit de map halen.
- **Stand in v1:** aan, regel zonder AI (`klaargezet.mjs:1-4`).
- **Wie:** alleen de eigenaar en niet het agent-account; voor ieder ander 404 (`klaargezet.mjs:26`). Op het portaal toegestaan voor de eigenaar (`server.mjs:283`).
- **Schermen:** de Home van het portaal (`portaal/portaal.js:149-162`).
- **Routes, functie of taak:** `GET /api/klaargezet` (`klaargezet.mjs:28`), `GET /api/klaargezet/:id` (`klaargezet.mjs:29`); `lijst` (`klaargezet.mjs:15`).
- **Regels:**
  - De map uit `DZT_KLAARGEZET`, met een vaste terugval (`klaargezet.mjs:12`).
  - Alleen bestanden die op `.pdf` eindigen, op naam gesorteerd; id = plek in de lijst (`klaargezet.mjs:14-16`).
  - Een bestand dat tussen lezen en opvragen verdwijnt, wordt overgeslagen (`klaargezet.mjs:17-22`).
- **Gegevens:** de map op de server; geen tabel.
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `lijst`, `maakKlaargezet`, `MAP` | `klaargezet.mjs:12-36` |
| Aansluiting | `server.mjs:989` |

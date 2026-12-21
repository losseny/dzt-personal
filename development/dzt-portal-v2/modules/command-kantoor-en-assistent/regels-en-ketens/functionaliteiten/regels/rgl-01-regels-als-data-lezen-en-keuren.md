# RGL-01 Regels als data: lezen en keuren

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de regels van DZT Regels staan als JSON in `regels/werkstromen.json`. Elke ronde leest het systeem het bestand opnieuw en keurt elke regel. Een ongeldige regel valt weg met een fout; de geldige draaien door. Een nieuwe regel vraagt geen herstart.
- **Stand in v1:** aan, onder de flag `regels` van de ronde (RGL-02). `[gecontroleerd]`.
- **Wie:** geen gebruiker; het bestand wordt in git geschreven (commentaar `regels/routes.mjs:2`, `regels/kern.mjs:2-3`). Wie het bestand mag aanpassen staat niet in de code `[onbekend]`.
- **Schermen:** geen scherm. De fouten komen terug in `GET /api/regels` (RGL-14) en als rode ronde in Instellingen › Achtergrond (`regels/routes.mjs:92`).
- **Routes, functie of taak:** `leesRegels` (`regels/routes.mjs:49-53`), `valideer` (`regels/kern.mjs:163-185`).
- **Regels:**
  - Een onleesbaar bestand of ongeldige JSON gooit de code `definitie_onleesbaar` (`regels/routes.mjs:51`).
  - Geen lijst: geen regels, fout `geen lijst` (`regels/kern.mjs:164`).
  - `id`: 3 tot 60 tekens a-z, 0-9 en -, uniek (`regels/kern.mjs:170-171`).
  - `zin`: 10 tot 300 tekens (`regels/kern.mjs:172`).
  - `stand`: `aan`, `schaduw` of `uit` (`regels/kern.mjs:160`, `regels/kern.mjs:173`).
  - `wanneer.soort` moet een bekende trigger uit `TRIGGERS` zijn (`regels/kern.mjs:168`, `regels/kern.mjs:174`); elk ander veld moet bij die trigger horen en door zijn keuring komen; verplichte velden moeten er zijn (`regels/kern.mjs:175-178`).
  - `dan`: een niet-lege lijst uit `voorstel` en `melding`, altijd met `voorstel` (`regels/kern.mjs:160`, `regels/kern.mjs:179`). `melding` alleen bij een trigger met `melding: true` (`regels/kern.mjs:180`).
  - Dubbele acties in `dan` worden samengevoegd (`regels/kern.mjs:182`).
- **Gegevens:** leest het bestand `regels/werkstromen.json`; geen tabel.
- **Toets:** `regels/toets.mjs:14` (blok keuring), `regels/toets.mjs:253` (kapotte definitie), `orders/toets.mjs:19` (`valideer` voor `order_blokkade`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `valideer`, `ACTIES`, `STANDEN` | `regels/kern.mjs:163`, `regels/kern.mjs:160` |
| `leesRegels`, `BESTAND` | `regels/routes.mjs:49`, `regels/routes.mjs:17` |

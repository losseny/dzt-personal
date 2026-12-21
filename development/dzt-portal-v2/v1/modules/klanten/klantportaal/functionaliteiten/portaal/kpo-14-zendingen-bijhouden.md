# KPO-14 Zendingen bijhouden door de eigenaar

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar voegt per order een zending toe of werkt hem bij: omschrijving, vervoerder, tracking en zes datums. De klant ziet de stand als trein (KPO-13).
- **Stand in v1:** aan; geen flag in de routes (`klantportaal/routes.mjs:606-627`). Het blok op de klantkaart laadt via `GET /api/mijn` en toont zonder de flag `klantportaal` alleen een melding (`app.js:9171-9172`).
- **Wie:** alleen de eigenaar (`klantportaal/routes.mjs:607`, `klantportaal/routes.mjs:617`).
- **Schermen:** Command, klantkaart, blok Mijn DZT (klantportaal), onderdeel Zendingen (`app.js:9206-9220`, `app.js:9233`).
- **Routes, functie of taak:** `POST /api/zendingen` (`klantportaal/routes.mjs:606-615`); `PUT /api/zending/:id` (`klantportaal/routes.mjs:616-627`); `keurZending` (`klantportaal/routes.mjs:114-121`).
- **Regels:** nieuw vraagt een omschrijving van 1 tot 200 tekens (`klantportaal/routes.mjs:116`). Vervoerder uit een vaste lijst (`klantportaal/routes.mjs:112`, `klantportaal/routes.mjs:117`). Tracking 6 tot 40 letters of cijfers, spaties eruit (`klantportaal/routes.mjs:118`). Datums als JJJJ-MM-DD of leeg (`klantportaal/routes.mjs:119`). Nieuw alleen bij een offerte die niet afgewezen of vervallen is (`klantportaal/routes.mjs:609`). Wijzigen met `row_version`, anders 409 (`klantportaal/routes.mjs:620`). Audit `zending.nieuw` en `zending.gewijzigd` (`klantportaal/routes.mjs:613`, `klantportaal/routes.mjs:625`).
- **Gegevens:** schrijft `zending`, `audit_event`; leest `offerte`.
- **Toets:** `klantportaal/toets.mjs:329`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/zendingen'`, `'PUT /api/zending/:id'`, `keurZending` | `klantportaal/routes.mjs:606`, `:616`, `:114` |
| `zendingVorm` | `app.js:9206` |

# PRV-12 Verbouwing: kaarten beheren

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kaart toevoegen, openen en wijzigen (titel, stap, status, wie, datum, kosten, notitie), naar een andere stap slepen of
  verwijderen.
- **Stand in v1:** achter de flag `cc.verbouwing` (false, `migraties/602-verbouwing.sql:61`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#verbouwing`: het venster Kaart of Nieuwe kaart (`vbKaartVenster`, `app.js:9280-9307`); slepen tussen kolommen
  (`app.js:9329`, `app.js:9337`); + Kaart onder een kolom (`app.js:9344`).
- **Routes, functie of taak:** `POST /api/verbouwing` met `{ kaart }` (`verbouwing/routes.mjs:143-153`), `{ kaartWijzig }`
  (`verbouwing/routes.mjs:154-167`) of `{ kaartWeg }` (`verbouwing/routes.mjs:168-172`); `kaartVelden` (`verbouwing/routes.mjs:26-36`).
- **Regels:**
  - Titel 1 tot 200 tekens; status `todo`, `bezig`, `wacht` of `klaar`; wie hooguit 120 tekens; datum of leeg; kosten in hele centen
    als tekst van hooguit twaalf cijfers; notitie hooguit 2000 tekens (`verbouwing/routes.mjs:16`, `verbouwing/routes.mjs:28-33`).
  - Een nieuwe kaart draagt een `sleutel` (uuid) van het toestel; twee keer opslaan blijft één kaart (`verbouwing/routes.mjs:144`,
    `verbouwing/routes.mjs:150`, `migraties/602-verbouwing.sql:27`).
  - Wijzigen en verwijderen vragen id en `row_version`; verouderd = 409 (`verbouwing/routes.mjs:55-61`).
  - Naar een andere stap: de kaart komt onderaan die stap (`verbouwing/routes.mjs:159-162`).
  - Verwijderen vraagt op het scherm bevestiging (`app.js:9304-9306`).
- **Gegevens:** schrijft `personal_verbouwing.taak`; leest `personal_verbouwing.stap`.
- **Toets:** `verbouwing/toets.mjs:59`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kaartVelden`, `taakVan` | `verbouwing/routes.mjs:26`, `verbouwing/routes.mjs:55` |
| `case 'kaart'`, `'kaartWijzig'`, `'kaartWeg'` | `verbouwing/routes.mjs:143`, `154`, `168` |
| `vbKaartVenster` | `app.js:9280` |

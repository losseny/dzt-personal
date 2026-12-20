# ZOE-13 Alles weg en Ongedaan

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker haalt al zijn meldingen in één keer weg en kan precies die groep terugzetten.
- **Stand in v1:** aan.
- **Wie:** elk aangemeld account behalve de agent; alleen de eigen regels (`inbox/routes.mjs:37`, `inbox/routes.mjs:47`, `inbox/routes.mjs:52`).
- **Schermen:** de knop Alles weg in de kop van het venster (`inbox/inbox.js:267-277`).
- **Routes, functie of taak:** `POST /api/inbox` met `{ allesWeg: true }` (optioneel `zonderGesprek: true`) of `{ allesTerug: stempel }` (`inbox/routes.mjs:45-54`).
- **Regels:**
  - Bij `allesWeg` mag er alleen `zonderGesprek` naast staan, anders 400 (`inbox/routes.mjs:46`).
  - Alle eigen regels die nog niet weg zijn, krijgen hetzelfde tijdstip in `weg`; met `zonderGesprek` niet de soorten `chat` en `genoemd` (`inbox/routes.mjs:47`).
  - Het antwoord geeft het aantal en een stempel: het tijdstip in UTC tot op de microseconde, als tekst (`inbox/routes.mjs:47-48`). Zonder geraakte regels is de stempel `null`.
  - `allesTerug` moet de enige sleutel zijn en de vorm `JJJJ-MM-DDTUU:MM:SS.microseconden` hebben, anders 400 (`inbox/routes.mjs:51`).
  - `allesTerug` zet `weg = NULL` op de eigen regels met precies dat tijdstip; een regel die eerder los is weggeveegd, blijft weg (`inbox/routes.mjs:52`).
  - Het scherm toont na afloop het aantal ("1 melding weg" of "N meldingen weg") met de knop Ongedaan (`inbox/inbox.js:274`).
  - De knop staat er alleen als er regels zijn en het venster niet op Chat staat (`inbox/inbox.js:267`).
- **Gegevens:** schrijft `inbox.weg`.
- **Toets:** `inbox/toets.mjs` (regels 125-150).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tak `allesWeg` | `inbox/routes.mjs:45-49` |
| Tak `allesTerug` | `inbox/routes.mjs:50-54` |
| Knop Alles weg | `inbox/inbox.js:267-277` |

# KTH-23 Eigen meldingen en check-in lezen

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega leest zijn eigen laatste meldingen met de stand en de uitkomst; daarbij zijn check-in van de lopende week met de vraag of de check-in openstaat.
- **Stand in v1:** aan (`kantoor/feedback.mjs:159-193`). `[gecontroleerd]`.
- **Wie:** iedereen behalve de agent (`kantoor/feedback.mjs:160`); dezelfde sloten als KTH-19 (`server.mjs:239`, `server.mjs:267`, `server.mjs:328`, `server.mjs:349`). De rijbeveiliging toont alleen eigen rijen (`migraties/1062-feedback.sql:37`).
- **Schermen:** Mijn meldingen in de schil van het portaal (`dzt-schil.js:750`); Home in het portaal (`portaal/portaal.js:266`, module home); de MCP-tool `mijn_meldingen` (`urenmcp/mcp.mjs:522-526`, module team-mcp).
- **Routes, functie of taak:** `GET /api/feedback` zonder `alle=1` (`kantoor/feedback.mjs:159`, `kantoor/feedback.mjs:179-191`).
- **Regels:**
  - De laatste tien eigen meldingen (`kantoor/feedback.mjs:179`), met de kolommen van `KOLOMMEN` zonder de indeling van het model en zonder het besluit van de eigenaar (`kantoor/feedback.mjs:145-153`).
  - Het oordeel en de notitie van Claude alleen bij `opgelost` of `vraag`; de commit nooit (`kantoor/feedback.mjs:183-190`).
  - De check-in van de week waar hij over gaat (`checkinWeek`: maandag vóór 12:00 de vorige week, `kantoor/feedback.mjs:39`, `kantoor/feedback.mjs:180-181`), met `open` (donderdag tot en met maandag 12:00, `kantoor/feedback.mjs:41`), `maand` (de eerste week van de maand, `kantoor/feedback.mjs:43`) en `teamlid` (niet finance, partner, marketing, klant of agent en niet de eigenaar, `kantoor/feedback.mjs:48`, `kantoor/feedback.mjs:182`).
  - Leest in een transactie die alleen leest (`kantoor/feedback.mjs:162`, `learning/stof.mjs:337`).
- **Gegevens:** leest `feedback`, `release`.
- **Toets:** `kantoor/toets-feedback.mjs:72-77`, `kantoor/toets-feedback.mjs:139-147`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/feedback'`, `KOLOMMEN` | `kantoor/feedback.mjs:159`, `kantoor/feedback.mjs:145` |
| `checkinWeek`, `checkinOpen`, `maandWeek`, `GEEN_TEAM` | `kantoor/feedback.mjs:39`, `kantoor/feedback.mjs:41`, `kantoor/feedback.mjs:43`, `kantoor/feedback.mjs:48` |

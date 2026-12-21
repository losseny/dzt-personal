# PUI-06 De dagronde van Voortgang

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk uur kijkt de server of een bron vandaag nog aan de beurt is; vanaf 17:30 (Amsterdam) leest hij de items in en maakt hij met dagstatus aan de status-PDF en het mailvoorstel.
- **Stand in v1:** achter de flag `voortgang` (true); de PDF en het voorstel alleen per bron met `dagstatus` (beginwaarde false, `migraties/1316-voortgang.sql:27`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de server handelt als de eigenaar (`server.mjs:2003`, `voortgang/routes.mjs:235`, `voortgang/routes.mjs:240-241`).
- **Schermen:** geen scherm. Het vak Voortgang toont `dagstatus om 17:30 aan` of `uit` (`werk/scherm.js:3707`).
- **Routes, functie of taak:** taak `voortgang`, elke `60 * 60e3` ms (`server.mjs:2002-2006`), soort `regel` (`achtergrond.mjs:47`); `voortgangRonde` (`voortgang/routes.mjs:211-254`).
- **Regels:**
  - Vlag uit geeft `uit`; voor 17:30 `buiten` (`voortgang/routes.mjs:212-214`).
  - Alleen bronnen van een project dat niet afgerond en niet on hold is; met dagstatus als er vandaag nog geen status is, zonder dagstatus als er vandaag nog niet gelezen is (`voortgang/routes.mjs:215-217`).
  - Zonder eigenaar: fout `geen_eigenaar` (`voortgang/routes.mjs:219`).
  - Per bron een eigen transactie; een fout zet een code in `voortgang_bron.fout` en houdt de andere niet tegen; het volgende uur probeert het opnieuw (`voortgang/routes.mjs:221-250`, commentaar `voortgang/routes.mjs:9-11`).
  - Zonder dagstatus alleen inlezen en `gelezen_op` zetten, geen PDF en geen voorstel (`voortgang/routes.mjs:233-238`).
  - Zonder sheet en zonder plekken: code `geen_bron` (`voortgang/routes.mjs:226`).
  - Het log noemt alleen het project-id en de code (`voortgang/routes.mjs:247`, `server.mjs:2004`).
- **Gegevens:** zoals PUI-03 en PUI-05.
- **Toets:** `voortgang/toets.mjs:204`, `voortgang/toets.mjs:217`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voortgangRonde`, `tijdNL`, `dagNL` | `voortgang/routes.mjs:211`, `voortgang/routes.mjs:29`, `voortgang/routes.mjs:28` |
| `elke('voortgang', …)` | `server.mjs:2002` |

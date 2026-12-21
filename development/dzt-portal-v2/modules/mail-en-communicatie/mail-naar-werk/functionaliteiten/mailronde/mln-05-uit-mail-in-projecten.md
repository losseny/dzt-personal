# MLN-05 Uit mail in Projecten

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet in Projecten onder de keuze Uit mail welke taken de mailronde neerzette, met de stand van de ronde en de laatste rondes in tellingen.
- **Stand in v1:** aan; geen flag op de route (`mail/mailronde.mjs:241-253`). De lijst is leeg zolang de ronde in de schaduw staat (MLN-04). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar: e-mail gelijk aan `EIGENAAR` en niet het agent-account, anders 404 (`mail/mailronde.mjs:239`, `server.mjs:931`). De keuze Uit mail op het scherm staat er voor wie `command` heeft en geen partner is (`werk/scherm.js:1941`).
- **Schermen:** Projecten, keuze Uit mail (`werk/scherm.js:1912-1942`).
- **Routes, functie of taak:** `GET /api/mailronde` (`mail/mailronde.mjs:241-253`), geregistreerd in `server.mjs:931`.
- **Regels:**
  - Taken met `extern_bron = 'mail-ronde'` die open zijn of in de laatste zeven dagen afgerond; eerst open, dan `project?`, dan prioriteit, dan nieuwste; hooguit 200 (`mail/mailronde.mjs:244-248`).
  - De laatste vijf rondes uit `mail_ronde_log` met tijdvak, stand, status, tellingen en het aantal voorstellen (`mail/mailronde.mjs:249`).
  - Alle lopende projecten met klantnaam, voor de keuze Naar project (`mail/mailronde.mjs:250`).
  - Het scherm toont het label `mail-ronde` niet, wel `project?` als waarschuwing; een deadline voorbij vandaag als laat (`werk/scherm.js:1929-1931`).
- **Gegevens:** leest `projectstap`, `project`, `gebruiker`, `mail_ronde_log`, `klant`, `feature_flag`.
- **Toets:** `mail/toets-mailronde.mjs:140-154` (alleen de eigenaar, stand, rondes en taken).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakMailrondeRoutes`, `'GET /api/mailronde'` | `mail/mailronde.mjs:238`, `mail/mailronde.mjs:241` |
| `uitMail` | `werk/scherm.js:1914` |

# MLN-07 De schakelaars van de mailronde op de server

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server zet iemand met de rol eigenaar de mailronde uit, in de schaduw of aan, draait hij een ronde nu of vergelijkt hij de rondes met de taken van deze bron.
- **Stand in v1:** aan als opdrachtregel (`mail/mailronde.mjs:273-294`). `[gecontroleerd]`.
- **Wie:** wie `node mail/mailronde.mjs` op de server kan draaien; de database opent met de rol `eigenaar` (`mail/mailronde.mjs:276`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `node mail/mailronde.mjs stand | schaduw | uit | aan | nu | vergelijk` (`mail/mailronde.mjs:273-294`).
- **Regels:**
  - `aan` zet `mail.ronde` aan en `mail.ronde.schaduw` uit; `schaduw` andersom; `uit` beide uit (`mail/mailronde.mjs:277-281`). Bij `aan` drukt hij af dat dit alleen op het Ja van de eigenaar mag; de code houdt dat niet tegen (`mail/mailronde.mjs:279`).
  - `nu` draait één ronde met het huidige uur als geforceerd tijdvak, ook buiten 08 en 13 uur (`mail/mailronde.mjs:282`, `mail/mailronde.mjs:182`).
  - `vergelijk` drukt per ronde de tellingen af en hoeveel gekozen gesprekken ook een taak van deze bron hebben (`mail/mailronde.mjs:283-291`).
  - Altijd aan het eind de stand (`mail/mailronde.mjs:292`).
- **Gegevens:** schrijft `feature_flag`; leest `mail_ronde_log`, `projectstap`, `mail_threads`.
- **Toets:** geen toets gevonden voor de opdrachtregel.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdrachtregel | `mail/mailronde.mjs:274` |

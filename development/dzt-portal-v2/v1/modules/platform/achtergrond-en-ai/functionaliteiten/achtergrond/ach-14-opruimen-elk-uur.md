# ACH-14 Opruimen elk uur

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een taak wist elk uur oude bonnen van opdrachten, verlopen sessies, oude foute inlogpogingen en oude afgekeurde webaanvragen.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm; de taak `opruimen` staat in ACH-13.
- **Routes, functie of taak:** geen route; de taak `opruimen` met interval `3600e3` (`server.mjs:2208`); functie `ruimOp(db)` (`achtergrond.mjs:270-276`). Dezelfde ronde roept ook `werknemersOpruimen` van een andere module aan (`server.mjs:2208`).
- **Regels:**
  - `command_receipt`: rijen met `tijd` ouder dan 90 dagen (`achtergrond.mjs:271`).
  - `sessie`: rijen waarvan `verloopt` of `max_tot` voorbij is (`achtergrond.mjs:272`).
  - `inlog_fout`: rijen met `op` ouder dan 1 dag (`achtergrond.mjs:273`).
  - `web_aanvraag_afgekeurd`: rijen met `op` ouder dan 100 dagen (`achtergrond.mjs:274`).
  - Het antwoord is `{ status: 'ok', bonnen, sessies }` met de aantallen gewiste bonnen en sessies (`achtergrond.mjs:275`).
- **Gegevens:** schrijft (wist) `command_receipt`, `sessie`, `inlog_fout`, `web_aanvraag_afgekeurd`.
- **Toets:** `toets.mjs:308-327`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ruimOp` | `achtergrond.mjs:270` |
| De taak `opruimen` | `server.mjs:2208` |

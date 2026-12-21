# KTM-08 De trechter van vier weken

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per week (vanaf maandag) over de laatste vier weken: leads voorgesteld, verbonden, geaccepteerd, bericht gestuurd, in gesprek, offertes verstuurd en offertes akkoord.
- **Stand in v1:** aan; geen model. `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** "Trechter, laatste 4 weken" onder de briefing (`app.js:10426-10429`).
- **Routes, functie of taak:** `GET /api/kantoor`, veld `trechter` (`kantoor/routes.mjs:487`); `leesTrechter` (`kantoor/bronnen.mjs:122-135`). `server.mjs` importeert hem ook (`server.mjs:188`).
- **Regels:** weken in Amsterdamse tijd (`kantoor/bronnen.mjs:123-125`). Een lead die bij het importeren is uitgesloten telt niet als voorgesteld (`kantoor/bronnen.mjs:127`). Een leesfout geeft `null` en de rest van het Kantoor gaat door (`kantoor/routes.mjs:487`).
- **Gegevens:** leest `kantoor_lead`, `offerte_versie`.
- **Toets:** `kantoor/toets.mjs:1070`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesTrechter`, `TRECHTER` | `kantoor/bronnen.mjs:122`, `app.js:10404` |

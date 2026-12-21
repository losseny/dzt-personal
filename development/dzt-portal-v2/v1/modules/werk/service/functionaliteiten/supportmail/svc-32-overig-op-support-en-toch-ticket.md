# SVC-32 Overig op support en Toch ticket

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat de intake of de brug niet als ticket nam, staat een week in de bak Overig op support, met per regel Toch ticket.
- **Stand in v1:** lezen achter `werk`; Toch ticket ook achter `werk.schrijver` (`werk/support.mjs:330`, `werk/support.mjs:338`). `[gecontroleerd]`.
- **Wie:** lezen iedereen met toegang die het scherm Tickets ziet (`werk.gebruiken`, `werk/scherm.js:459`); de route zelf kijkt alleen naar toegang (`werk/support.mjs:330`).
- **Schermen:** het ingeklapte vak Overig op support onder Tickets (`werk/scherm.js:490`, `werk/scherm.js:565-580`).
- **Routes, functie of taak:** `GET /api/werkruis` (`werk/support.mjs:329-334`), `POST /api/werkruis/:id/ticket` (`werk/support.mjs:337-354`); `ruisOpruimen` (`werk/support.mjs:110`).
- **Regels:** de lijst toont de laatste 7 dagen, hooguit 200 (`werk/support.mjs:331-332`). Elke intakeronde en brugronde wist regels zonder ticket die ouder zijn dan 7 dagen (`werk/support.mjs:110`, `werk/support.mjs:196`, `werk/spiegel.mjs:278`). Toch ticket: niet als er al een ticket van is (409, `werk/support.mjs:341`). Uit de brug: titel en tekst uit Linear, bron `intake`, niet als er al een ticket met dat Linear-id is (`werk/support.mjs:342-348`). Uit de mailbox: dezelfde regel als de intake, de klant via de Notion-domeinen (`werk/support.mjs:349-353`). Wie het deed, staat in `ticket_door` (`werk/support.mjs:346`, `werk/support.mjs:352`).
- **Gegevens:** leest en schrijft `werk_ruis`; leest `support_bericht`; schrijft `werkitem`, `werk_mail`, `werkbericht`.
- **Toets:** `werk/toets-a.mjs` (Toch ticket).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkruis'`, `'POST /api/werkruis/:id/ticket'`, `ruisOpruimen` | `werk/support.mjs:329`, `werk/support.mjs:337`, `werk/support.mjs:110` |
| `ruisDeel`, `RUIS` | `werk/scherm.js:568`, `werk/scherm.js:567` |

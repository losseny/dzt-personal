# KTM-42 Leads keuren

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op het bureau van marketing staat per lead het connectieverzoek. De eigenaar zegt Akkoord of Niet verbinden met een knop, of zegt in de chat wat hij wil (akkoord, nee, een andere tekst); marketing zet dat dan als één voorstel klaar en pas Ja legt het vast.
- **Stand in v1:** aan. `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** knoppen op het bureau van marketing (`app.js:10438-10445`); het gesprek met marketing.
- **Routes, functie of taak:** `POST /api/kantoor {lead: {id, besluit, gezien}}` (`kantoor/routes.mjs:523-531`); actie `leads` (keuring `kantoor/kern.mjs:569-590`, uitvoeren `kantoor/motor.mjs:655-660`); `besluit` (`kantoor/leads.mjs:104-141`); het bureau (`kantoor/kern.mjs:307-317`).
- **Regels:** akkoord geldt alleen voor de tekst die de eigenaar zag (`gezien`): de opgeslagen tekst moet gelijk zijn, anders 409 (`kantoor/routes.mjs:525-528`, `kantoor/leads.mjs:129-132`). Alleen leads met stand voorstel of akkoord (`kantoor/leads.mjs:98-103`). Een nieuwe tekst gaat terug als voorstel (`kantoor/leads.mjs:135-136`). In de chat: alleen als het eigen bericht van de eigenaar een besluit is (`isLeadBesluit`, `kantoor/kern.mjs:629`, `kantoor/motor.mjs:894-895`), de lead noemt (of "alle") en het besluit in zijn woorden staat (`kantoor/kern.mjs:580-584`, `kantoor/kern.mjs:634-638`); hooguit 25 besluiten, elke lead één keer (`kantoor/kern.mjs:570-574`). Aanpassen kan het besluit en de tekst; akkoord op een voorgestelde nieuwe tekst kan niet (`kantoor/kern.mjs:782-798`). Versturen doet het portaal nooit; na akkoord zegt de zin dat Claude in de browser verbindt (`kantoor/motor.mjs:659`). Audit `kantoor.lead_<besluit>` (`kantoor/routes.mjs:529`).
- **Gegevens:** schrijft en leest `kantoor_lead`.
- **Toets:** `kantoor/toets.mjs:1078`, `kantoor/toets.mjs:1091`, `kantoor/toets.mjs:1096`, `kantoor/toets.mjs:1109`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| tak `lead` in de POST, `besluit`, tak `leads` in `keurEen`, `noemtLead`, `LEAD_JA` | `kantoor/routes.mjs:523`, `kantoor/leads.mjs:104`, `kantoor/kern.mjs:569`, `kantoor/kern.mjs:634`, `kantoor/kern.mjs:630` |

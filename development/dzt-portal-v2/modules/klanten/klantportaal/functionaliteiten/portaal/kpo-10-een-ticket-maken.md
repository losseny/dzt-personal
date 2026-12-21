# KPO-10 Create a ticket: een vraag of wijzigingsverzoek wordt een ticket

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de klant kiest een onderwerp, schrijft zijn vraag en kiest DZT support of iemand uit zijn projectteam. Er ontstaat een ticket met bron `klant`. Vanaf een apparaat, een kabel, System of een beveiligingsupdate opent het formulier met onderwerp change en een begintekst (Request a change).
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** alleen rol `klant` (`klantportaal/routes.mjs:541`).
- **Schermen:** `/mijn#ask` (`klantportaal/scherm.js:726-750`); Request a change (`klantportaal/scherm.js:57`, `:638`, `:653`, `:670`, `:416`).
- **Routes, functie of taak:** `POST /api/mijnvraag` (`klantportaal/routes.mjs:539-558`); `TEAM_VAN_KLANT` (`klantportaal/routes.mjs:46-52`); `maakTicket` uit `werk/routes.mjs` (`klantportaal/routes.mjs:552`).
- **Regels:** onderwerp system, change, order, quote of other; 5 tot 4000 tekens (`klantportaal/routes.mjs:543-544`). Hooguit 10 vragen per account per dag, geteld in de audit onder een advisory lock (`klantportaal/routes.mjs:31`, `klantportaal/routes.mjs:545-548`). Leeg Aan = DZT support (Triage); anders moet de gekozen persoon in het projectteam staan, dan staat het ticket op zijn naam (`klantportaal/routes.mjs:549-551`, `klantportaal/routes.mjs:555`). Het projectteam: actieve teamleden met `werk.gebruiken` die leider zijn van een lopend project van de klant of een open taak of ticket van de klant hebben; niet de rollen agent, klant, partner, stagiair, marketing of kantoorscherm; de klant ziet alleen de voornaam (`klantportaal/routes.mjs:46-52`). De titel is een vaste kop plus de eerste regel tot 120 tekens (`klantportaal/routes.mjs:553-555`). Geen mail, geen model (`klantportaal/routes.mjs:538`). Audit `klantportaal.vraag` (`klantportaal/routes.mjs:556`). Na versturen opent het scherm het nieuwe ticket (`klantportaal/scherm.js:743`).
- **Gegevens:** schrijft `werkitem` (via `maakTicket`), `audit_event`; leest `gebruiker`, `rol_permissie`, `project`, `projectstap`, `werkitem`.
- **Toets:** `klantportaal/toets.mjs:282`, `klantportaal/toets.mjs:289`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/mijnvraag'`, `TEAM_VAN_KLANT`, `MAX_VRAGEN_PER_DAG` | `klantportaal/routes.mjs:539`, `:46`, `:31` |
| `vraag`, `wijzigVraag`, `vraagVoor` | `klantportaal/scherm.js:726`, `:57`, `:56` |

# VND-31 De klantbriefing

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een afspraak met een klant: wie, wat er loopt (offertes, deals, todo's), de laatste mail en open tickets. Ook los voor één klant.
- **Stand in v1:** aan (`dag/routes.mjs:1108-1127`, `dag/routes.mjs:579-585`, `dag/routes.mjs:682-687`).
- **Wie:** alleen de eigenaar (`dag/routes.mjs:683`, `dag/routes.mjs:1084`).
- **Schermen:** het startscherm en Je dag via `GET /api/dag`; Voorbereiden in Command (`app.js:2500`); de kopie voor onderweg (`app.js:5327`).
- **Routes, functie of taak:** `GET /api/dag`, veld `briefing` (`dag/routes.mjs:1141`); `GET /api/klantbriefing/:id` (`dag/routes.mjs:682`); `briefingAfspraak`, `briefingUit` (`dag/kern.mjs:318`, `dag/kern.mjs:338`); `briefingLos` (`dag/voorbereiding.mjs:247`).
- **Regels:**
  - De klant via de deelnemers of de volle naam; anders de klant die de voorbereidingscheck vond (afkorting, Notion, maildomein) (`dag/routes.mjs:1108-1112`).
  - Geen zekere klant: "onbekende klant" (`dag/kern.mjs:340`).
  - Tickets alleen via een Linear-project dat in Notion aan de klant gekoppeld is, nooit op naam (`dag/kern.mjs:333-336`).
  - Offertes concept of verstuurd; deals Proposal of Negotiation (`dag/kern.mjs:343-345`).
  - Elke bron mag `null` zijn: dat staat in `niet`, nooit "geen" (`dag/kern.mjs:334-335`).
  - Bewaard 5 minuten per afspraak en klant (`dag/routes.mjs:52`, `dag/routes.mjs:1121`).
  - Klantbriefing los: 404 als de klant niet bestaat (`dag/routes.mjs:684-685`).
- **Gegevens:** leest `klant`; via `GET /api/klanten`, `/api/klanten/:id` en `/:id/contact` (module klanten).
- **Toets:** `dag/toets.mjs:104`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantBriefing`, `GET /api/klantbriefing/:id` | `dag/routes.mjs:580`, `dag/routes.mjs:682` |
| `lijktKlant`, `klantUitTekst`, `briefingAfspraak`, `briefingUit` | `dag/kern.mjs:300-360` |

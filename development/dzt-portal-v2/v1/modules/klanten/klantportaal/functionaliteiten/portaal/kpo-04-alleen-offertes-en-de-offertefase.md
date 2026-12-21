# KPO-04 Alleen offertes en contracten; de offertefase

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per klant kan het portaal beperkt zijn tot offertes en contracten: dan bestaan alleen Quotes, Orders, Maintenance en Create a ticket. Los daarvan toont het scherm een klant met alleen offertes (geen project, ticket, order of contract) alleen Quotes en Create a ticket en opent hij op Quotes.
- **Stand in v1:** de beperking per klant staat achter de kolom `klant.portaal_alleen_offertes` (false, `migraties/1242-klant-alleen-offertes.sql:4`); de offertefase is aan in het scherm.
- **Wie:** iedereen die het portaal van die klant ziet.
- **Schermen:** `/mijn`: `offertefase`, `zichtbaar` en `huidig` (`klantportaal/scherm.js:68-73`); de tabbalk in de offertefase (`klantportaal/scherm.js:95`).
- **Routes, functie of taak:** `alleenOffertes` (`klantportaal/routes.mjs:245`); in `GET /api/mijn` (`klantportaal/routes.mjs:379-381`); de weigering in `GET /api/mijnsysteemdoc/:id`, `GET /api/mijntekening/:id`, `GET /api/mijnmodel/:id`, `GET /api/mijndocument/:id`, `GET /api/mijnfactuur/:id` en `POST /api/mijnreactie` (`klantportaal/routes.mjs:396`, `:407`, `:419`, `:431`, `:455`, `:568`).
- **Regels:** `GET /api/mijn` leest alles en laat projecten, acties, tickets, documenten, links, logins, facturen, systeem, oplevering en voortgang leeg (`klantportaal/routes.mjs:379-381`). Een pagina zonder inhoud staat niet in het menu; een adres ernaar opent Overview of in de offertefase Quotes (`klantportaal/scherm.js:69-73`). Hoe de kolom wordt gezet: geen route of scherm in deze module gevonden `[onbekend]`.
- **Gegevens:** leest `klant.portaal_alleen_offertes`.
- **Toets:** `klantportaal/toets.mjs:238`.
- **Zekerheid:** `[gecontroleerd]`; wie de kolom zet `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `alleenOffertes` | `klantportaal/routes.mjs:245` |
| `offertefase`, `zichtbaar`, `huidig` | `klantportaal/scherm.js:68`, `klantportaal/scherm.js:69`, `klantportaal/scherm.js:72` |

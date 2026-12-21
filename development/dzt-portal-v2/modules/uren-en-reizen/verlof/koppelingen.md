# Verlof: koppelingen

**Module:** [Verlof](verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat Verlof ervan gebruikt of wat zij van Verlof gebruikt | Vindplaats |
|---|---|---|
| Uren | Het scherm Verlof staat in het bestand van de Uren-app, met menu-item, hash, titel en icoon | `urenapp/urenapp.js:117`, `urenapp/urenapp.js:1512-1604`, `urenapp/urenapp.js:1623`, `urenapp/urenapp.js:1654`, `urenapp/urenapp.js:1682-1714` |
| Uren | Mijn week leest `GET /api/verlof?week=` voor de dagen, het weekdoel, de gaten en de vorm (VRL-14) | `urenapp/urenapp.js:287-299`, `urenapp/urenapp.js:324-327`, `urenapp/urenapp.js:558-559` |
| Uren | De herinnering bij een lege dag slaat een goedgekeurde hele vakantiedag over; zij leest de tabel `verlof` zelf | `urenapp/herinnering.mjs:24-26` |
| Uren | Verlof leest de geschreven uren uit `uur` voor het overwerk | `verlof/routes.mjs:151-152` |
| Uren | `/api/verlof` staat in `UREN_PAD`, de lijst van paden op de host `uren.` | `server.mjs:239`, `server.mjs:1336` |
| HR | Contracturen (`contract_min`) en een eigen verlofrecht (`verlofrecht_min`) zet de eigenaar in HR › Gegevens; de route `PUT /api/hr/:id` keurt ze. Verlof leest de HR-map | `portaal/portaal.js:2666-2675`, `hr/kern.mjs:31`, `hr/kern.mjs:43-45`, `hr/routes.mjs:23`, `hr/routes.mjs:68-71`, `hr/routes.mjs:91-99`; gelezen in `verlof/routes.mjs:137-138` |
| Fit | De eigenaar wordt herkend met `isFitEigenaar` | `verlof/routes.mjs:19`, `fit/routes.mjs:17` |
| Mail | De feestdagen voor de werkdagen komen uit `feestdag` | `verlof/routes.mjs:20`, `mail/planblok.mjs:70-73` |
| Wie is waar | Roept `metVerlof` aan en toont de persoon als vrij zonder reden (VRL-15) | `wieiswaar/routes.mjs:27`, `wieiswaar/routes.mjs:78`, `wieiswaar/routes.mjs:112` |
| Inbox | Het belletje: tabel `inbox`, label `Verlof` in het scherm | `verlof/routes.mjs:167-169`, `inbox/inbox.js:19`, `migraties/1550-verlof.sql:43-51` |
| Portaal (schil) | `portaalMag` laat de paden van `UREN_PAD` toe op het portaal | `server.mjs:276`, `server.mjs:1404` |
| Proef (scripts) | `PROEF_VERLOF=1` zet de vlaggen aan en schrijft HR-mappen en aanvragen als proefgegevens (namen niet overgenomen) | `scripts/proef.mjs:139-150` |
| Kern (server) | Registratie van de routes met `EIGENAAR` en `nu`; transactie en Idempotency-Key | `server.mjs:55`, `server.mjs:962`, `server.mjs:1133-1141` |
| Hulp | `eis`, `inKring`, `audit`, `vlag` | `verlof/routes.mjs:18`, `hulp.mjs:5`, `hulp.mjs:14`, `hulp.mjs:18`, `hulp.mjs:33` |

Andere vermeldingen van het woord verlof in de code (de agenda-herkenning in `mail/planblok.mjs:57-58`, `mail/cc-dagzin.js`, `reiskosten.mjs:12`, `vandaag/wie.mjs:46`, `vandaag/moment.mjs:10`, `urenapp/herinnering.mjs:18`) gaan over tekst in de agenda of in mail, niet over de tabel `verlof` of de routes van deze module `[gecontroleerd]` op de gevonden regels.

## Extern

Geen. De module verstuurt geen mail, push of bericht naar buiten (`verlof/routes.mjs:2-3`, `migraties/1550-verlof.sql:8`; geen andere uitgang in `verlof/routes.mjs`).

## Claude (MCP)

Geen MCP-tool van deze module gevonden. Het agent-account valt buiten de kring en is nooit de eigenaar voor Verlof (`hulp.mjs:13-14`, `verlof/routes.mjs:142-143`).

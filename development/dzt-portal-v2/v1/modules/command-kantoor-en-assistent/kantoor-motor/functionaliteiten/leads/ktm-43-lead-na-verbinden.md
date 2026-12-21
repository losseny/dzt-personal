# KTM-43 Lead na verbinden

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lead loopt verder na het connectieverzoek: verbonden of mislukt, geaccepteerd met een voorgesteld eerste bericht, bericht akkoord, gestuurd en in gesprek. In gesprek staat hij bij sales om in de pipeline te zetten. Een mislukte lead of een nee kan terug.
- **Stand in v1:** aan via het script en de knoppen. `[gecontroleerd]`
- **Wie:** het script (Claude in de browser van de eigenaar) voor verbonden, mislukt, geaccepteerd en gestuurd; de eigenaar voor akkoord, nee en in gesprek.
- **Schermen:** knoppen Akkoord, Nee en In gesprek op het bureau van marketing (`app.js:10442-10445`); de lead in gesprek op het bureau van sales (`kantoor/kern.mjs:313`).
- **Routes, functie of taak:** `markeer`, `geaccepteerd`, `herstel` (`kantoor/leads.mjs:156-187`); de tak na verbinden in `besluit` (`kantoor/leads.mjs:107-126`); `openLeads` (`kantoor/leads.mjs:147-150`); `scripts/kantoor-leads.mjs`.
- **Regels:** de volgorde verbonden, geaccepteerd, bericht, gestuurd, gesprek (`migraties/205-kantoor-lead-vervolg.sql:5`). Verbonden of mislukt alleen vanaf akkoord; gestuurd alleen vanaf bericht (`kantoor/leads.mjs:169-176`). Een eerste bericht 10 tot 600 tekens, alleen vanaf verbonden (`kantoor/leads.mjs:182-186`). Een nee terughalen: na een bericht terug naar geaccepteerd, zodat er geen tweede connectieverzoek komt (`kantoor/leads.mjs:152-163`). Open voor marketing: voorstel tot en met bericht, gestuurd hooguit 30 dagen; voor sales in gesprek hooguit 60 dagen; hooguit 60 rijen (`kantoor/leads.mjs:143-150`).
- **Gegevens:** schrijft en leest `kantoor_lead`.
- **Toets:** `kantoor/toets.mjs:1050`, `kantoor/toets.mjs:1133`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `markeer`, `geaccepteerd`, `herstel`, `openLeads` | `kantoor/leads.mjs:169`, `kantoor/leads.mjs:182`, `kantoor/leads.mjs:156`, `kantoor/leads.mjs:147` |

# KNS-18 Een vervolgactie plannen en afvinken

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een volgende actie op een kans zetten met een opvolgdatum (of zonder) en een open actie op klaar zetten. De eerstvolgende open actie is de "volgende actie" en de opvolgdatum van de kans.
- **Stand in v1:** aan; zie KNS-13 voor de flag. `[gecontroleerd]`.
- **Wie:** de eigenaar altijd; een ander alleen met de flag `sales.eigen_pipeline` aan en het recht `deal.schrijven`; nooit het agent-account (`salesdb/kansen.mjs:255-260`).
- **Schermen:** DZT Sales › kans › Volgende actie (`salesapp/salesapp.js:575-582`). Opvolgen zet een actie via dezelfde functie (KNS-28).
- **Routes, functie of taak:** `POST /api/kansen/:id/actie { opdracht, actie, deadline }` of `{ opdracht, klaar }` (`salesdb/kansen.mjs:319`); `zetActie` (`salesdb/kansen.mjs:233-251`).
- **Regels:** `opdracht` is een uuid en het id van de nieuwe actie; dezelfde opdracht nog eens maakt niets dubbel (`salesdb/kansen.mjs:234`, `salesdb/kansen.mjs:247-250`). De actie is één regel van hooguit 200 tekens (`salesdb/kansen.mjs:244-245`). De deadline is leeg of een dag vanaf vandaag; er is geen bovengrens (`salesdb/kansen.mjs:246`). Afvinken zet `status = 'klaar'` en `klaar_op`; een al afgevinkte actie geeft geen fout, een onbekende 404 (`salesdb/kansen.mjs:237-242`). Een actie wordt nooit verwijderd: de app mag niet `DELETE` op `deal_actie` (`migraties/1166-saleskansen.sql:96`). Historie `actie`; audit `deal.actie` of `deal.actieklaar` (`salesdb/kansen.mjs:240`, `salesdb/kansen.mjs:249`). De eerstvolgende open actie: vroegste deadline, zonder deadline achteraan, dan de oudste (`salesdb/kansen.mjs:89`).
- **Gegevens:** schrijft `deal_actie`, `deal_historie`, `audit_event`.
- **Toets:** `salesdb/toets-kansen.mjs:90` (A: opvolgactie overal gelijk).
- **Zekerheid:** `[gecontroleerd]`. De status `vervallen` bestaat in de tabel (`migraties/1166-saleskansen.sql:46`); geen gelezen code zet hem.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zetActie` | `salesdb/kansen.mjs:233` |

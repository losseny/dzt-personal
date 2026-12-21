# PRJ-53 Een overdracht van werk plannen en bijstellen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Verplaatst (21 december 2026):** het bestand `werk/overleg.mjs` hoort sinds het besluit van Losseny van 21 december 2026 bij de module service; de beschrijving staat nu in [svc-63-een-overdracht-van-werk-plannen-en-bijstellen.md](../../../service/functionaliteiten/overleg/svc-63-een-overdracht-van-werk-plannen-en-bijstellen.md). De tekst hieronder is de beschrijving van voor de verplaatsing.

- **Wat:** al het open werk van één collega op een ingangstijd naar een of meer ontvangers overdragen: open tickets en dev-items, open projecttaken, terugkerende tickets en de projecten die hij leidt. Het voorstel per stuk werk wordt bij elke lezing opnieuw berekend; een eigen keuze per regel gaat voor. Ontvangers wijzigen, namen zonder account noteren en stoppen kan tot de uitvoering.
- **Stand in v1:** lezen met de vlag `werk`; maken en wijzigen ook met `werk.schrijver` (`werk/overleg.mjs:137`, `werk/routes.mjs:121-125`). De uitvoering is PRJ-54.
- **Wie:** `werk.beheren` (`werk/overleg.mjs:137`, `werk/overleg.mjs:226`).
- **Schermen:** Werk, `#overdracht`, alleen voor `werk.beheren`, bereikbaar uit Wie doet wat (`overdrachtScherm`, `werk/scherm.js:3417-3468`, `werk/scherm.js:3408`, `werk/scherm.js:4995`). Er is in het scherm geen knop om een nieuwe overdracht te maken `[gecontroleerd]` (alleen Ontvangers wijzigen en Stop, `werk/scherm.js:3445-3456`).
- **Routes, functie of taak:** `GET /api/werkoverdracht` (`werk/overleg.mjs:225-231`); `POST /api/werkoverdracht` (`werk/overleg.mjs:232-242`); `PUT /api/werkoverdracht/:id` (`werk/overleg.mjs:243-258`); `POST /api/werkoverdracht/:id/keuze` (`werk/overleg.mjs:260-272`); `voorvertoning` (`werk/overleg.mjs:44-82`); `verdeel` (`werk/kern.mjs:394`).
- **Regels:**
  - Lezen: de laatste 10 overdrachten met voorvertoning, het team en of de schakelaar aan staat (`werk/overleg.mjs:227-230`).
  - Maken: van wie is een bestaand account; per collega hooguit één lopende overdracht (unieke index; ook bij gelijktijdig maken 409) (`werk/overleg.mjs:234-239`, `migraties/1168-service-los.sql:47`). Ontvangers: 1 tot 10 bestaande accounts, niet de collega zelf, geen dubbelen (`werk/overleg.mjs:145-149`). Ontbrekende namen hooguit 10 van hooguit 80 tekens (`werk/overleg.mjs:150`). Ingang een tijdstip met tijdzone (`werk/overleg.mjs:151`).
  - Wie geen werk mag krijgen (niet in `TEAM`), staat in `ongeldig` met de reden (`werk/overleg.mjs:47-49`).
  - Wijzigen: `row_version` klopt; niet na uitvoeren of stoppen; `gestopt` kan alleen op ja; een keuze voor iemand die geen ontvanger meer is, vervalt (`werk/overleg.mjs:247-255`).
  - Keuze: soort `werkitem`, `projectstap`, `terugkerend` of `projectleider`; naar een van de ontvangers, of null = terug naar het voorstel (`werk/overleg.mjs:265-269`).
  - Audit `werkoverdracht.nieuw`, `werkoverdracht.gewijzigd`, `werkoverdracht.keuze` (`werk/overleg.mjs:240`, `werk/overleg.mjs:256`, `werk/overleg.mjs:270`).
- **Gegevens:** schrijft `werk_overdracht`, `werk_overdracht_keuze`, `audit_event`; leest `werkitem`, `projectstap`, `project`, `klant`, `werk_terugkerend`, `werk_overdracht_regel`, `gebruiker`, `rol_permissie`.
- **Toets:** `werk/toets-service.mjs:264`.
- **Zekerheid:** `[gecontroleerd]`; `verdeel` in `werk/kern.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voorvertoning`, `maakOverlegRoutes`, `keurOntvangers` | `werk/overleg.mjs:44`, `werk/overleg.mjs:136`, `werk/overleg.mjs:145` |
| `verdeel` | `werk/kern.mjs:394` |
| `overdrachtScherm` | `werk/scherm.js:3417` |

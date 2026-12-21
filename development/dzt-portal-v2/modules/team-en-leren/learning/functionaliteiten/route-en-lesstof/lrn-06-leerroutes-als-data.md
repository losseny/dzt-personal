# LRN-06 De leerroutes als data

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vier routes staan vast in de code, elk als weken met sessies. Een sessie is een leertekst (de tekst schrijft het model) of een opdracht: een lab op het testsysteem met stappen, wat er ingeleverd moet worden en een checklist. De opdracht zelf komt nooit van het model. Per route een reis met per week een station, een mijlpaal en een plaatje.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** wie een profiel heeft, krijgt de route uit `learning.profiel.route`.
- **Schermen:** de reis op het startscherm (LRN-11); de opdracht onder een stuk (`learning.js:618-623`).
- **Routes, functie of taak:** geen route. `ROUTES`, `sessiesVan`, `sessieVan`, `reisVan`, `MIJLPALEN`, `STATION_BEELD`, `SESSIE_BEELD`, `BRONNEN`, `VASTE_MS`, `WERKWIJZE`, `PROFIEL` in `learning/route.mjs`.
- **Regels:**
  - De routes: `it` met acht weken (`learning/route.mjs:57-289`), `dev` met zes weken waarvan week 3 tot 6 nog zonder sessies (`learning/route.mjs:290-333`), `lead` met acht weken en een eigen lezer en dilemma per sessie (`learning/route.mjs:337-530`), `basis` met drie eigen weken en daarna de weken van `it`, verder genummerd (`learning/route.mjs:542-650`).
  - De sleutel van een sessie is route plus nummer (`it1.1`); de database laat alleen `basis`, `it`, `dev` en `lead` toe (`learning/route.mjs:674`, `migraties/1003-learning-basis-stuk.sql:3`).
  - Toegestane webbronnen: vijf domeinen, Milestone voorop; GitHub alleen onder `/milestonesys/` (`learning/route.mjs:30-36`). Drie vaste Milestone-pagina's voor de poging zonder internet (`learning/route.mjs:41-45`).
  - De reis telt alleen voortgang: een leertekst is af als hij gelezen is, een opdracht als de laatste inlevering goed is; een week is behaald als zijn laatste sessie af is; station 0 is Week 0 (`learning/route.mjs:697-712`).
  - De sessieplaatjes staan als eigen svg in `learning/beelden/` en worden geserveerd onder `/learning/<naam>.svg` (`learning/route.mjs:657-671`, `server.mjs:1246`).
  - In de stappen van opdrachten staan namen van collega's (bijvoorbeeld `learning/route.mjs:354`; namen niet overgenomen).
- **Gegevens:** geen tabel; `learning.stuk.onderdeel` en `learning.stuk.opdracht` nemen de sleutel en de opdracht over.
- **Toets:** `learning/toets.mjs:24` (de pure delen: routes, Week 0, keuring), `learning/toets.mjs:34` (plaatjes en filmpjes).
- **Zekerheid:** `[gecontroleerd]`. Het aantal sessies per route is niet geteld.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ROUTES`, `ROUTES.basis` | `learning/route.mjs:56`, `learning/route.mjs:542` |
| `sessiesVan`, `sessieVan`, `reisVan` | `learning/route.mjs:674`, `learning/route.mjs:713`, `learning/route.mjs:697` |
| `BRONNEN`, `VASTE_MS`, `bronVan`, `WERKWIJZE`, `PROFIEL` | `learning/route.mjs:30`, `learning/route.mjs:41`, `learning/route.mjs:46`, `learning/route.mjs:15`, `learning/route.mjs:24` |
| `SESSIE_BEELD`, `MIJLPALEN`, `STATION_BEELD` | `learning/route.mjs:657`, `learning/route.mjs:679`, `learning/route.mjs:685` |

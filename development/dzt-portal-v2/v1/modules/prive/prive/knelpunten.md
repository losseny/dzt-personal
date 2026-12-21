# Privé: knelpunten

**Module:** [Privé](prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

1. **Geen ingang om een Fit-plan in te lezen.** `seed` wordt alleen door de toets en het proefscript aangeroepen (`fit/toets.mjs:59`,
   `scripts/proef.mjs:286`); de import is op 20 november 2026 weggehaald (`scripts/fit.mjs:4`). Zonder plan toont Fit alleen "Er is nog geen
   trainingsplan ingelezen." (`app.js:9819`). Een nieuw plan of een nieuw programma vraagt dus code; de sleutel van het programma staat vast
   in de code (`fit/opslag.mjs:7`). Of dat in de praktijk speelt, is `[onbekend]`.
2. **Het menu-item Verbouwing staat er altijd.** Ook met `cc.verbouwing` uit en voor iedereen die Alles in Command ziet (`app.js:567`);
   de andere privé-items hebben wel een voorwaarde (`app.js:564-566`). Voor iemand anders dan de eigenaar geeft het scherm dan "Verbouwing
   staat uit." (`app.js:9313`), wat ook het bestaan van het onderdeel laat zien.
3. **Het rapport loopt los van de schakelaar van Groei.** Met `groei.rapport` aan en `cc.groei` uit maakt de taak rapporten met een model,
   die daarna niet te lezen zijn (`groei/rapport.mjs:222`, `server.mjs:991`).
4. **Een mislukt rapport blijft mislukt.** De periode wordt vóór de modelaanroep geclaimd; zonder het script komt er geen nieuwe poging
   (`groei/rapport.mjs:213-220`).
5. **Vaste paden en namen in de code.** Een Windows-pad met een gebruikersnaam voor Python (`groei/leren.mjs:34`) en voor het bestand van het
   rapport (`groei/rapport.mjs:23`); een naam in de sleutel van het Fit-programma (`fit/opslag.mjs:7`), in de verboden zoekwoorden
   (`groei/leren.mjs:405`), in de bronregel van de investeringspoort (`financien/scherm.js:184`), in de vaste teksten van de poort
   (`financien/kern.mjs:19-22`) en in de bron van instellingen en begroting (`financien/routes.mjs:122`, `financien/routes.mjs:126`,
   `financien/routes.mjs:150`); een klantnaam in een toets (`groei/rapport-toets.mjs:14`). Namen niet overgenomen. Kan het bestand van het
   rapport niet gelezen worden, dan gaat het stil verder zonder eigen woorden (`groei/rapport.mjs:123`).
6. **Staat in het geheugen van het proces.** De tijd van de laatste leerbatch (`groei/leren.mjs:465`) en "niets te melden" van de coach
   (`fit/coach.mjs:56`) gaan bij een herstart verloren. Het commentaar noemt het gevolg voor de coach: hooguit één extra lezing.
7. **Instellingen van Financiën zonder versiecontrole.** De update op `finance.instelling` controleert geen `row_version`; de laatste
   schrijver wint (`financien/routes.mjs:133`). De kansen worden gelezen en samengevoegd zonder slot (`financien/routes.mjs:125-126`).
8. **Een modelaanroep binnen een mutatie.** De vraag over een leerstuk wacht op het model binnen de transactie van de mutatie en houdt zo
   een verbinding vast (`groei/leren.mjs:582`), terwijl de server hooguit drie mutaties tegelijk toelaat bij een pool van vijf
   (`server.mjs:1117-1120`).
9. **Verschillende sloten per onderdeel.** Fit, Verbouwing en Groei hebben FORCE RLS in een eigen schema en blijven uit de bedrijfsback-up;
   `finance` en `strategie_*` hebben geen RLS en gaan wel mee in de bedrijfsback-up (`migraties/941-financien.sql:6`, `backup.mjs:136`).
   Fit, Verbouwing, Groei en leren controleren `ik.agent` niet in de route maar alleen via `AGENT_NOOIT`; `groeirapport` staat niet in
   `AGENT_NOOIT` en hangt af van de lijst `AGENT_ROUTES` (`server.mjs:380`, `server.mjs:392`).
10. **Eén onderdeel over twee modules.** De routes van Dagelijks leren staan in Groei, het scherm in Learning (`groei/leren.mjs:514`,
    `learning.js:860`, `app.js:9663-9670`).
11. **Strategie is alleen via Claude te vullen.** Het scherm heeft geen knop om een vraag of besluit vast te leggen (`portaal/portaal.js:2511`);
    `POST` en `PUT` worden in de gelezen code alleen door de MCP-tool en de toets gebruikt (`mcp-tools.mjs:605`).
12. **Gekopieerde code uit een ander project.** `fit/kern.mjs`, `fit/opslag.mjs`, `fit/agenda.mjs` en `fit/coachkern.mjs` zijn kopieën uit
    een ander project, deels in het Engels, met functies die in deze repo niemand aanroept: `mergeObservation` (`fit/agenda.mjs:19`),
    `onthoudZin` (`fit/coachkern.mjs:298`), `deleteProgram` (`fit/opslag.mjs:144`) (`fit/kern.mjs:1`, `fit/coachkern.mjs:2`).
13. **Een vlag die de inventaris niet vindt.** De sleutels van de coach worden opgebouwd uit de categorie (`fit/coach.mjs:22`); zoeken op de
    letterlijke sleutel in de code vindt ze alleen in een script (`scripts/meldingen.mjs:17`).

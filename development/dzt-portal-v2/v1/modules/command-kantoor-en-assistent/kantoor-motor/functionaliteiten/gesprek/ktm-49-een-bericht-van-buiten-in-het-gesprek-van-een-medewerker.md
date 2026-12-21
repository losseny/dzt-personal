# KTM-49 Een bericht van buiten in het gesprek van een medewerker

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerscript zet een tekst uit een bestand als bericht van een medewerker in zijn eigen gesprek, gericht aan de eigenaar. Het is bedoeld voor werk dat buiten de motor gebeurt; het commentaar noemt de wekelijkse LinkedIn-lijst van marketing, gemaakt door een geplande Claude-taak in de browser van de eigenaar (`scripts/kantoor-bericht.mjs:2-3`). Het model wordt niet aangeroepen en er gaat niets naar buiten (`scripts/kantoor-bericht.mjs:3`, `scripts/kantoor-bericht.mjs:13-18`).
- **Stand in v1:** aan; een losse opdracht `npm run kantoor:bericht -- <medewerker> <bestand.md>` (`package.json:75`, `scripts/kantoor-bericht.mjs:1`). Geen flag. `[gecontroleerd]`
- **Wie:** wie het script op de server draait. Het script opent de database met de standaardrol `runtime`, niet met de eigenaar-rol (`scripts/kantoor-bericht.mjs:13`, `db.mjs:16-17`). Welke geplande taak het in productie aanroept, staat niet in de repo `[onbekend]`.
- **Schermen:** geen eigen scherm. Het bericht staat daarna in het gesprek van die medewerker, dat `GET /api/kantoor?gesprek=<medewerker>` leest (de laatste 40 berichten, `kantoor/routes.mjs:364-368`; KTM-14).
- **Routes, functie of taak:** geen route; het script `scripts/kantoor-bericht.mjs`.
- **Regels:**
  - De eerste waarde moet een medewerker uit `KANTOOR` zijn (`isMedewerker`, `kantoor/kern.mjs:154`); ook `chef` en `board` gelden daarbij als medewerker (`kantoor/kern.mjs:14`, `kantoor/kern.mjs:17`). Ontbreekt de medewerker of het pad, dan toont het script het gebruik en stopt met code 2 (`scripts/kantoor-bericht.mjs:10`).
  - De tekst komt uit het bestand en wordt aan beide kanten bijgeknipt (`scripts/kantoor-bericht.mjs:11`). Leeg of langer dan 6000 tekens: melding met het aantal tekens en stoppen met code 2 (`scripts/kantoor-bericht.mjs:12`); dezelfde grens staat in de database (`migraties/201-kantoor.sql:14`). Een eigen afhandeling voor een bestand dat niet bestaat staat er niet in (`scripts/kantoor-bericht.mjs:11`).
  - Eén rij in `kantoor_bericht` met een nieuwe `randomUUID` als `id`; `gesprek` en `van` zijn allebei de medewerker; `aan` staat vast op de id van de eigenaar (`scripts/kantoor-bericht.mjs:15`, naam niet overgenomen).
  - `actie`, `over`, `onderzoek` en `lid` worden niet gezet; `prive` krijgt de beginwaarde false (`scripts/kantoor-bericht.mjs:15`, `migraties/514-kantoor-prive.sql:3`). Het bericht telt daardoor mee als geschiedenis die de motor bij een volgende vraag in dat gesprek aan het model geeft (`geschiedenis`, `kantoor/motor.mjs:378-381`).
  - Het script schrijft niets in `kantoor_open`: er komt geen taak in de wachtrij (`scripts/kantoor-bericht.mjs:13-18`).
  - De uitvoer noemt alleen de medewerker en het aantal tekens, niet de inhoud (`scripts/kantoor-bericht.mjs:16-17`).
  - Geen audit-regel en geen controle op de omgeving in het script (`scripts/kantoor-bericht.mjs:1-18`). Welke database het raakt, hangt af van `UREN_PG` (`db.mjs:17-19`).
- **Gegevens:** schrijft `kantoor_bericht`; leest een bestand op de server.
- **Toets:** geen toets gevonden (gezocht op `kantoor-bericht` en `kantoor:bericht`: alleen `package.json`, `docs/module-kantoor-opdracht.md` en het script zelf).
- **Zekerheid:** `[gecontroleerd]`; of en hoe vaak de geplande taak het script in productie draait, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De controle van de invoer | `scripts/kantoor-bericht.mjs:9-12` |
| De INSERT in `kantoor_bericht` | `scripts/kantoor-bericht.mjs:15` |
| `isMedewerker`, `KANTOOR` | `kantoor/kern.mjs:154`, `kantoor/kern.mjs:12` |
| `geschiedenis` | `kantoor/motor.mjs:378` |
| `npm run kantoor:bericht` | `package.json:75` |

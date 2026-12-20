# RIT-10 Ritten nalopen

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor een periode terug toont het scherm per dag zonder rit de mogelijke ritten: afspraken met een fysieke plaats uit de eigen agenda en eigen reisuren (taak `Travel hours`) met de klant als bestemming. Per voorstel kiest de medewerker Zakelijk (een rit met eigen auto en km) of Privé; per dag kan hij Hele dag geen rit kiezen. Er wordt niets opgeslagen zonder klik.
- **Stand in v1:** aan; geen flag (`ritnalopen.mjs:18-54`).
- **Wie:** `rit.eigen`, alleen de eigen ritten (`ritnalopen.mjs:19`, `ritnalopen.mjs:23-24`). In de Uren-app staat de knop niet voor de rol stagiair (`urenapp/urenapp.js:627`); in Command staat het menu-item alleen zonder `rit.overzicht` (`app.js:246`).
- **Schermen:** Uren-app `#ritnalopen` en de knop Ritten nalopen op Mijn week (`urenapp/urenapp.js:627`, `urenapp/urenapp.js:1629`, `urenapp/urenapp.js:1654`); Command `#ritnalopen`, doorgestuurd naar `/urenapp#ritnalopen` (`app.js:121`); vanuit Ritten en bonnen de knop Eigen ritten nalopen (`ritten/schermen.js:122`). Het scherm zelf: `toonRitNalopen` (`ritten/schermen.js:32-100`).
- **Routes, functie of taak:** `GET /api/ritnalopen?van=&tot=` (`ritnalopen.mjs:18`); opslaan met `POST /api/ritten` (`ritten/schermen.js:42`, RIT-02); km met `GET /api/ritafstand` (`ritten/schermen.js:37`, RIT-12); bedrag met `GET /api/ritvergoeding` (`ritten/schermen.js:55`, RIT-07).
- **Regels:**
  - De periode is hooguit 100 dagen (`ritnalopen.mjs:14`, `ritnalopen.mjs:21`); het scherm vraagt van 91 dagen vóór gisteren tot en met gisteren (`ritten/schermen.js:33`).
  - Een dag is af met een echte rit of met een rit `geen` zonder agendapunt; een agendapunt is af als er een rit op dat punt staat, ook `geen` met notitie Privé (`ritnalopen.mjs:22-28`).
  - Agenda: dezelfde filter als de urensuggesties en daarna alleen een fysieke plaats (`ritnalopen.mjs:32`, `ritnalopen.mjs:39-40`; `agendaSuggesties` en `fysiekePlek` uit `uren.mjs`). Alleen als de agenda van hetzelfde e-mailadres is (`ritnalopen.mjs:37`).
  - Een fout bij het lezen van de agenda geeft `agenda_fout` en de reisuren blijven staan (`ritnalopen.mjs:36`, `ritten/schermen.js:96-97`).
  - Reisuren: per dag en project de som van de minuten op de taak met de naam `Travel hours`, met het adres van de klant als bestemming (regeleinden worden komma's) en de notities als toelichting tot 200 tekens (`ritnalopen.mjs:46-52`).
  - Dagen staan nieuwste eerst (`ritnalopen.mjs:53`).
  - Zakelijk schrijft vervoer `eigen_auto`, betaald `geen` en de km die de medewerker bevestigt; zonder km weigert het scherm (`ritten/schermen.js:72-77`).
  - Privé bij een agendapunt: een rit `geen` op dat punt; bij reisuren de hele dag (`ritten/schermen.js:78-81`). Hele dag geen rit: een rit `geen` met de notitie "Nagelopen: geen rit met eigen auto" (`ritten/schermen.js:88-89`).
  - De km worden per bestemming één keer en één voor één gevraagd (`ritten/schermen.js:36-37`, `ritten/schermen.js:99`).
- **Gegevens:** leest `rit`, `uur`, `taak`, `project`, `klant`; de agenda via de agendalezer (module Vandaag en dag).
- **Toets:** `toets.mjs:1006-1024` (voorstellen, Privé per punt, maximaal 100 dagen, zonder agenda, dag met een rit valt weg).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakRitNalopenRoutes`, `'GET /api/ritnalopen'`, `MAX_DAGEN`, `toonRitNalopen`, `optieRij`, `dagKaart` | `ritnalopen.mjs:16`, `ritnalopen.mjs:18`, `ritnalopen.mjs:14`, `ritten/schermen.js:32`, `ritten/schermen.js:47`, `ritten/schermen.js:85` |

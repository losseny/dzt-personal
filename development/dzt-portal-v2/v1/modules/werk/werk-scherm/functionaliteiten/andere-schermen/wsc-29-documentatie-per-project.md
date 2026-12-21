# WSC-29 Documentatie per project

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Inhoudelijk hoort dit scherm bij de module project-documenten (`werk/projectdoc.mjs`); de engineering ook (`werk/engineering.mjs`, PDO-33 tot en met PDO-39). Hier staat alleen welke schermen de schil ervoor heeft en welke routes ze gebruiken.

- **Wat:** per project de documentatie van de apparaten (camera's, servers, clients, netwerk, intercom, spares, documenten, inloggen op afstand): een lijst of tegels per soort, een profiel per apparaat, de plekken, een live overzicht met tekeningen, de engineering met kabels, foto's, wachtwoorden tonen, vervangen, de geschiedenis, verbindingen en het projectlog.
- **Stand in v1:** aan. Met een schakelaar aan toont `#doc/<project>` tegels en lagen; welke schakelaar dat is, staat niet in het scherm (`r.punten`, `werk/scherm.js:2345-2348`) `[onbekend]`.
- **Wie:** `werk.gebruiken` of partner (`werk/scherm.js:4995`); een partner kan `#doc/<id>/engineering` niet openen (`werk/scherm.js:4993`, zie de knelpunten).
- **Schermen:** `#doc/<id>` (`documentatie`, `werk/scherm.js:2342`), `#doc/<id>/soort/<soort>`, `#doc/<id>/groep/<naam>`, `#doc/<id>/plekken` (`werk/scherm.js:5005`), `#doc/<id>/<rij>` (`docProfiel`, `werk/scherm.js:3028`), `#doc/<id>/live` (`docLive`, `werk/scherm.js:2948`), `#doc/<id>/engineering` (`engineeringPagina`, `werk/scherm.js:2689`).
- **Routes, functie of taak:** `GET` en `POST /api/projectdoc/:id`, `/api/projectdoc/:id/verbindingen`, `/api/projectdoc/:id/sessieeinde`; `PUT` en `DELETE /api/projectdocrij/:id` met `foto`, `storingen`, `verbind`, `vervang`, `voorklant`, `wachtwoord`; `/api/projectdocpunt/:id` (POST, PUT, DELETE); `/api/projectdocfoto/:id`; `/api/projectdocmodel/:id`; `/api/projectdocgevonden/:id`; `/api/projectdocmelding/:id`; `/api/projectdoctekeningen/:id`, `/api/projectdoctekening/:id`; `/api/projectdockabels/:id`, `/api/projectdockabel/:id`, `/api/projectdocengineering/:id`; links naar `/api/projectdocrapport`, `/api/projectdockabellijst`, `/api/projectdocschema`; `/api/projectlog/:id` met `rapport` en `ongedaan` (alle in `werk/scherm.js:2297-3218`).
- **Regels:**
  - Het live overzicht ververst elke 60000 ms zolang het in beeld is, niet als het tabblad verborgen is, een venster open staat of een apparaat geplaatst wordt (`werk/scherm.js:2958`).
  - Inloggen op afstand staat bovenaan; Verbind opent een RustDesk-link alleen met een ID van 6 tot 12 cijfers, nooit met login of wachtwoord; de server en de publieke sleutel van RustDesk staan hard in de code (waarde niet overgenomen) (`werk/scherm.js:2579-2600`).
  - Wachtwoord tonen gaat via `POST /api/projectdocrij/:id/wachtwoord` (`werk/scherm.js:2599`); offline staat geen login, wachtwoord, IP of kabel op het toestel (WSC-16).
  - Foto's en wijzigingen van een regel mogen offline wachten (WSC-18); een botsing op een regel loopt via WSC-20.
- **Gegevens:** de tabellen achter de routes horen bij de module project-documenten.
- **Toets:** geen toets gevonden in de bronnen van deze module; `werk/toets-projectdoc.mjs` hoort bij project-documenten.
- **Zekerheid:** `[gecontroleerd]` voor de koppen en de aanroepen; de schermen zelf (2297-3218) zijn niet regel voor regel gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `documentatie`, `docLaag`, `docTabel`, `docBlad`, `docFotos` | `werk/scherm.js:2342`, `werk/scherm.js:2390`, `werk/scherm.js:2906`, `werk/scherm.js:3136`, `werk/scherm.js:3172` |
| `docProfiel`, `docLive`, `engineeringPagina`, `toegangBlok`, `verbindingenBlok` | `werk/scherm.js:3028`, `werk/scherm.js:2948`, `werk/scherm.js:2689`, `werk/scherm.js:2595`, `werk/scherm.js:2641` |
| `logKaart`, `mailKaart` | `werk/scherm.js:2310`, `werk/scherm.js:2304` |

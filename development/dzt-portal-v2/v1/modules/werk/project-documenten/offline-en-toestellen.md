# Project-documenten: offline en toestellen

**Module:** [Project-documenten](project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Het offline-deel staat in `werk/offline.js` en hoort bij het scherm van Werk; hier alleen wat de documentatie raakt.

- **Op het toestel:** na Offline beschikbaar (`werk/scherm.js:131-140`) de antwoorden van `/api/projectdoc/:id` en `/api/projectdoctekeningen/:id` in IndexedDB (`werk/offline.js:5-7`, `werk/offline.js:37`, `werk/offline.js:42`). Daaruit gaan login, wachtwoord, IP, kabels en de regels met soort `toegang` (`werk/offline.js:23-24`, `werk/offline.js:47-51`). Een pad met "wachtwoord" wordt nooit bewaard (`werk/offline.js:42`). De modelfoto's van het project worden ook bewaard (`werk/offline.js:389-392`). Een kopie telt 14 dagen na de laatste keer met verbinding (`werk/offline.js:6-7`).
- **De wachtrij:** alleen `PUT /api/projectdocrij/:id` (soort `doc`) en `POST /api/projectdocrij/:id/foto` (soort `foto`) van deze module mogen wachten (`werk/offline.js:29-31`). Een wijziging met login of nieuw wachtwoord wacht nooit (`werk/offline.js:287-288`). Een wijziging stuurt alleen de velden die anders zijn, met de `row_version` die het toestel kende (`werk/offline.js:86-87`, `werk/scherm.js:3165-3166`). De kopie op het toestel toont de wijziging meteen met het label "wijziging wacht op verbinding" (`werk/offline.js:294`, `werk/scherm.js:3097`).
- **Bij een botsing:** een 409 op een regel haalt de verse regel op en beslist per veld: wat aan de serverkant niet veranderde, gaat opnieuw; hetzelfde veld gewijzigd wordt een conflict met beide waarden en de keuze Mijn versie of Hun versie (`werk/offline.js:17-18`, `werk/offline.js:324-335`).
- **Foto's die er later bij kwamen:** het weghalen van een regel vergelijkt met de hoogste foto die het scherm kende (`werk/projectdoc.mjs:386-389`, `werk/scherm.js:3156`).
- **Wat niet offline kan:** een nieuwe regel, weghalen, wachtwoord tonen, Klant mag zien, plekken, tekeningen, kabels, Verbind (`werk/offline.js:29-36`, `werk/projectdoc.mjs:370`). Een klik op Verbind zonder verbinding gaat verloren (`werk/scherm.js:2613-2614`).
- **Op het toestel bij het scherm:** de foto wordt verkleind tot 1600 px, een tekening tot 3200 px (`werk/scherm.js:3205`, `werk/scherm.js:3020`).

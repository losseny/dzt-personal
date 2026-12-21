# Vandaag en dag: offline en toestellen

**Module:** [Vandaag en dag](vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Kopie van Open:** het scherm Open tekent eerst uit de IndexedDB-kopie van `/api/open` (inert) en daarna vers; een kopie van een andere dag of met een niet gelezen bron tekent niet (`app.js:7661`, `app.js:7681-7683`). De kopie zelf is het mechanisme van Command (module command).
- **Wachtrij:** staat Klaar op een mail in de wachtrij, dan valt die rij uit de kopie van Open (`app.js:7647-7654`).
- **Niet in de kopie:** `/api/open?vers`, `/api/moment`, `/api/dag`, `/api/dagtitels`, `/api/routesteller`, `/api/reis`, `/api/reisbijlage` (`app.js:7646`, `app.js:6976-6977`, `app.js:7043`, `app.js:5090`); de deelnemerslijst en de QR worden met `fetch` en `no-store` gehaald (`app.js:3504-3521`).
- **Mijn taken (`/tekst`):** geen kopie en geen wachtrij; zonder verbinding staat de fout op de pagina (`vandaag/tekst.js:25`, `vandaag/tekst.js:49`). Alleen de filterkeuze staat op het toestel (`vandaag/tekst.js:13-14`).
- **Pushtoestellen:** de bundels gaan alleen naar `push_toestel` van de eigenaar zonder `verlopen`; een verlopen toestel wordt gemarkeerd en daarna overgeslagen (`meldingen/bundel.mjs:100-108`).
- **Positie:** de app stuurt de positie alleen mee in `POST /api/onderweg`, `/api/afstand` en `/api/naarhuis`; de server bewaart hem niet (`dag/routes.mjs:994-996`, `dag/routes.mjs:1023-1024`).
- **Botsing:** een todo wordt vlak voor het schrijven vers gelezen; staat hij al dicht, dan 409 (`vandaag/todo.mjs:193-194`). Een regel van de takenlijst gaat met `row_version` naar de route van Werk (`vandaag/takenlijst.mjs:71-83`).

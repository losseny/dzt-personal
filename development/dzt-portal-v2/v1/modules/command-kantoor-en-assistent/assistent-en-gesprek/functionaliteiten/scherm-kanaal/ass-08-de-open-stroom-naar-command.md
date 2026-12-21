# ASS-08 De open stroom naar Command

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de open Command-app van de eigenaar houdt een verbinding (Server-Sent Events) open met de server. Daarover komt elke opdracht voor het scherm binnen die het gesprek met Claude stuurt.
- **Stand in v1:** aan; geen flag. De app opent de stroom na het laden en bij terugkomen in beeld (`app.js:6492`, `app.js:3936`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het e-mailadres van de eigenaar), nooit het agent-account (`scherm/routes.mjs:30`, `scherm/routes.mjs:37-38`). De app opent hem alleen als `isEigenaar()` waar is (`app.js:3929`, `app.js:3124`; e-mailadres in de code, niet overgenomen).
- **Schermen:** Command (alle schermen; de stroom loopt op de achtergrond).
- **Routes, functie of taak:** `GET /api/scherm/stroom`, buiten de gewone router (`server.mjs:1590-1591`); `stroom` (`scherm/routes.mjs:36-54`); in de app `schermStroom` (`app.js:3928-3935`).
- **Regels:**
  - Bij het openen eerst `retry: 3000` (`scherm/routes.mjs:41`) en de laatste opdracht als die hooguit 10 minuten oud is, gemerkt `herhaald: true` (`scherm/routes.mjs:26`, `scherm/routes.mjs:42-45`).
  - Elke 25 s een hartslag (`scherm/routes.mjs:29`, `scherm/routes.mjs:49`).
  - Meer open verbindingen per gebruiker kunnen tegelijk; bij sluiten valt de verbinding uit de lijst (`scherm/routes.mjs:46-53`).
  - De app verbindt zelf opnieuw na een gesloten verbinding, met een pauze die verdubbelt tot een minuut (`app.js:3934`).
  - De laatste opdracht staat alleen in het geheugen (`scherm/routes.mjs:32`).
- **Gegevens:** geen tabel.
- **Toets:** `scherm/toets.mjs:40` (POST en de stroom over een echte socket).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stroom`, `stromen`, `laatste` | `scherm/routes.mjs:36`, `scherm/routes.mjs:31`, `scherm/routes.mjs:32` |
| `schermStroom` | `app.js:3928` |
| De afhandeling buiten de router | `server.mjs:1591` |

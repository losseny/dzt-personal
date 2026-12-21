# KTH-01 Het offertedossier bij een offerte lezen

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een offerte toont Sales de kaart Offertedossier: de klantaanvraag met de streefdatum, per leverancier de stand van de prijsaanvraag met een kleur en de eerstvolgende stap.
- **Stand in v1:** aan; geen flag in de route (`kantoor/dossier.mjs:215-219`). `[gecontroleerd]`.
- **Wie:** `offerte.lezen` en `tarief.lezen` samen, anders 403 (`kantoor/dossier.mjs:216-217`). Rechten die met `tarief.` beginnen houdt alleen het account van de eigenaar (`server.mjs:322`, `server.mjs:524`). Op `portal.dztechnologies.dev` staat de route alleen in de lijst van de eigenaar (`server.mjs:293`).
- **Schermen:** Sales, het detail van een offerte: de kaart `dossierKaart` (`sales/schermen.js:2208-2235`), getoond op `sales/schermen.js:961`. Het scherm vraagt het dossier alleen op bij een offerte die geen import is en met `tarief.lezen` (`sales/schermen.js:729`). De kaart blijft weg zonder aanvraag, zonder inkoop en als de offerte geen concept is (`sales/schermen.js:2210`). Het scherm hoort bij de module Sales (zie [koppelingen](../../koppelingen.md)).
- **Routes, functie of taak:** `GET /api/offertes/:id/dossier` (`kantoor/dossier.mjs:215`); de inhoud komt uit `dossierLijst` met `alleen` (`kantoor/dossier.mjs:182`, `kantoor/dossier.mjs:218`).
- **Regels:** met `alleen` geldt de offerte met dat id, ongeacht de status (`kantoor/dossier.mjs:186`). Geen dossier geeft `null` (`kantoor/dossier.mjs:218`). Kleur en tekst per inkoopvraag: zie KTH-11. De Gmail-link naar de klantaanvraag en de inkoopgesprekken bouwt het scherm uit het thread-id (`sales/schermen.js:2211`). De stand van het opvolgen leest het scherm uit `opvolg_code`, met de teksten "zou opvolgen", "opvolgen: wacht op jouw ja", "opvolgen: je zei nee" en "opvolgen niet nodig" (`sales/schermen.js:2227`).
- **Gegevens:** leest `offerte`, `klant`, `mail_threads`, `offerte_inkoop` (`kantoor/dossier.mjs:183-190`).
- **Toets:** `kantoor/toets-dossier.mjs:175-181` (lezen en de 403 voor een manager); `portaal/toets.mjs:23` (het slot op het portaal).
- **Zekerheid:** `[gecontroleerd]`. Dat finance het dossier in productie niet ziet, volgt uit `server.mjs:524`; de toets zegt dat finance het wel ziet (`kantoor/toets-dossier.mjs:177`), zie [verschillen](../../verschillen-documentatie-en-code.md).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/offertes/:id/dossier'` | `kantoor/dossier.mjs:215` |
| `dossierLijst` | `kantoor/dossier.mjs:182` |
| `dossierKaart`, `DOSSIERKLEUR` | `sales/schermen.js:2209`, `sales/schermen.js:2238` |

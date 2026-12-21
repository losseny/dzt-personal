# KPO-48 De webpagina van een offerte serveren

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de bundel staat op `/offerte/<id>/v<n>/` met daaronder de bestanden en `api/comments` en `api/accept`. Bovenaan index.html zet de server een banner als er een nieuwere versie is of als DZT het akkoord bevestigde.
- **Stand in v1:** aan; voor de klant en het team achter de flag `klantportaal` (`webofferte/webofferte.mjs:332`), voor de eigenaar, een aangewezen meekijker en een linkgast niet (`webofferte/webofferte.mjs:327-331`).
- **Wie:** zie KPO-49.
- **Schermen:** `/offerte/<id>/v<n>/` op `mijn.`, op het portaal en de andere adressen (`server.mjs:359-360`, `server.mjs:1348`, `server.mjs:1404`, `server.mjs:1547`); de knop Open quote in Mijn DZT (`klantportaal/scherm.js:467`).
- **Routes, functie of taak:** `http` (`webofferte/webofferte.mjs:469-517`), aangeroepen buiten de gewone router (`server.mjs:1491`, `server.mjs:1547`); `metBanners` (`webofferte/webofferte.mjs:134-143`).
- **Regels:** zonder slash na de versie een 301 (`webofferte/webofferte.mjs:474`). `netlify/` en `api/` worden nooit als bestand geserveerd (`webofferte/webofferte.mjs:492`). CSP alleen eigen herkomst met inline script en stijl, `frame-ancestors 'self'` (`webofferte/webofferte.mjs:39-42`, `webofferte/webofferte.mjs:505`). ETag uit zip-hash en pad, niet voor index.html (`webofferte/webofferte.mjs:494-496`). Eén bereik (`Range`) voor video (`webofferte/webofferte.mjs:507-514`). De banner "replaced by v<n>" verschijnt alleen als de nieuwere versie uitgegeven is (`webofferte/webofferte.mjs:321-322`, `webofferte/webofferte.mjs:137`). Een POST op een vervangen versie geeft 409 (`webofferte/webofferte.mjs:373`). De agent krijgt 404 (`webofferte/webofferte.mjs:471`).
- **Gegevens:** leest `offerte_web`, `offerte_web_bestand`, `offerte_web_besluit`, `offerte`, `offerte_versie`.
- **Toets:** `webofferte/toets.mjs:131`, `webofferte/toets.mjs:229`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `http`, `metBanners`, `CSP` | `webofferte/webofferte.mjs:469`, `:134`, `:41` |
| `WEBOFFERTE`, `WEBOFFERTE_PAGINA` | `server.mjs:360`, `server.mjs:359` |

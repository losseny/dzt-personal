# PDO-24 Inloggen op afstand

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per project vastleggen hoe het team op afstand inlogt (de manier, het ID of adres, login en wachtwoord), bovenaan de documentatie, met kopiëren en bij RustDesk een knop Verbind.
- **Stand in v1:** aan; een toegangsregel is een regel in `projectdoc` met soort `toegang` (`werk/projectdoc.mjs:14-17`, `migraties/1197-projectdoc-toegang.sql:5-6`). `[gecontroleerd]`.
- **Wie:** zoals PDO-10 tot en met PDO-14; de knop + Toegang niet voor een partner (`werk/scherm.js:2604`).
- **Schermen:** Werk `#doc/<project>`, blok "Inloggen op afstand" op beide schermen (`toegangBlok`, `werk/scherm.js:2595-2623`; `werk/scherm.js:2386`, `werk/scherm.js:2448`) en de tegel `#doc/<project>/soort/toegang` (`werk/scherm.js:2419`). Zonder regel een melding "Niet vastgelegd" (`werk/scherm.js:2621`).
- **Routes, functie of taak:** de routes van PDO-11, PDO-12, PDO-14 en PDO-15; de link `rustdeskLink` (`werk/scherm.js:2589-2593`).
- **Regels:** de knop Verbind staat er alleen bij een regel met de naam `RustDesk` en een ID van 6 tot 12 cijfers (spaties mogen); hij opent `rustdesk://<ID>`, nooit met login of wachtwoord (`werk/scherm.js:2589-2593`, `werk/scherm.js:2612-2614`). De server en de publieke sleutel van de RustDesk-server staan vast in het scherm (`werk/scherm.js:2588`, waarde niet overgenomen). Een toegangsregel komt nooit in het rapport, de monitoring, Neryx of op het toestel (`werk/projectdoc.mjs:14-16`, `werk/projectdoc.mjs:778-779`, `neryx/doc.mjs:90`, `werk/offline.js:50-51`).
- **Gegevens:** `projectdoc` met soort `toegang`.
- **Toets:** `werk/toets-klantoverzicht.mjs:23-24` (`rustdeskLink`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toegangBlok`, `rustdeskLink`, `RUSTDESK` | `werk/scherm.js:2595`, `werk/scherm.js:2589`, `werk/scherm.js:2588` |

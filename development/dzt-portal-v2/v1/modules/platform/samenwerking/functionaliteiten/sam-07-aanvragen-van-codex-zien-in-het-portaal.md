# SAM-07 Aanvragen van Codex zien in het portaal

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet op het scherm Feedback een blok "Codex wil publiceren" met de aanvragen die gereviewd zijn: titel, branch, de eerste acht tekens van de commit en de bestanden.
- **Stand in v1:** aan: de route en het blok hangen niet aan de vlag. De tekst in het blok hangt af van `aan` uit het antwoord (`portaal/portaal.js:1592`); de vlag `codex.publicatie` begint uit (`migraties/1506-codex-publicatie.sql:19-21`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (het recht `cc.eigenaar` en het adres van de eigenaar) en nooit het agent-account; ieder ander krijgt 404 (`codex/publicatie.mjs:26`, `server.mjs:932`, `fit/routes.mjs:17`).
- **Schermen:** het portaal, `#feedback`, alleen als `ik.command` waar is (`portaal/portaal.js:2789`, `portaal/portaal.js:1580-1597`).
- **Routes, functie of taak:** `GET /api/codexpublicatie` (`codex/publicatie.mjs:29-34`); ingehangen in `server.mjs:932`; op de host van het portaal toegelaten via `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:282`, `server.mjs:309`, `server.mjs:1404`).
- **Regels:** het antwoord is `{ aan, rijen }`: de stand van de vlag en hooguit twintig rijen, eerst die in de stand `gereviewd`, daarna op `id` aflopend (`codex/publicatie.mjs:31-33`). De kolommen `basis` en `merge_sha` gaan niet mee (`codex/publicatie.mjs:31`). Het scherm toont alleen rijen met de stand `gereviewd`; zijn die er niet, dan is er geen blok (`portaal/portaal.js:1585-1586`). Mislukt het ophalen, dan valt het blok weg zonder melding (`portaal/portaal.js:1582`).
- **Gegevens:** leest `codex_publicatie` en `feature_flag`.
- **Toets:** `toets.mjs:254-255` (de eigenaar 200, een ander 404).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/codexpublicatie'`, `poort` | `codex/publicatie.mjs:29`, `codex/publicatie.mjs:26` |
| `feedbackScherm`, `cxBlok` | `portaal/portaal.js:1580`, `portaal/portaal.js:1584` |
| `PORTAAL_EIGENAAR_ROUTES` | `server.mjs:281-282` |

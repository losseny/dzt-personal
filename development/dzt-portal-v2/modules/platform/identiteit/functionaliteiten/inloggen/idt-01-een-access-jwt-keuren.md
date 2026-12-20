# IDT-01 Een Access-JWT keuren

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server stelt vast wie een aanvraag doet aan de hand van de JWT die Cloudflare Access in de kop `Cf-Access-Jwt-Assertion` meestuurt. De uitkomst is een e-mailadres, een `subject` en een `issuer`, of niets.
- **Stand in v1:** aan (`server.mjs:411-417`, `server.mjs:438`).
- **Wie:** iedereen die via een adres met Cloudflare Access binnenkomt.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de functies `keurAccessJwt` (`access.mjs:25-56`), `maakJwtCheck` (`access.mjs:62-83`) en `maakAccessCheck` (`access.mjs:86-93`), aangeroepen uit `maakWie` (`server.mjs:410-440`).
- **Regels:** Een token langer dan 8192 tekens of niet in drie delen is misvormd (`access.mjs:11`, `access.mjs:28-29`). Alleen `RS256`, vast in de code en niet uit het token gekozen (`access.mjs:33`). De sleutel wordt gezocht op `kid` tussen de RSA-sleutels (`access.mjs:34-35`). Eerst de handtekening (`access.mjs:46`), dan `iss` (`access.mjs:47`), `aud` (`access.mjs:48`), `exp`, `nbf` en `iat` met 60 seconden speling (`access.mjs:10`, `access.mjs:50-52`). Zonder e-mailadres of zonder `sub` is het geen persoon (`access.mjs:53-54`). Het e-mailadres gaat in kleine letters terug (`access.mjs:55`). De publieke sleutels worden opgehaald van `/cdn-cgi/access/certs` van het team met een tijdslimiet van 5000 ms (`access.mjs:67`, `access.mjs:88`), 3600e3 ms bewaard en bij een mislukte ronde hooguit elke 60e3 ms opnieuw geprobeerd (`access.mjs:77`). Zijn de sleutels ouder dan 86400e3 ms, dan is de uitkomst `onbereikbaar` (`access.mjs:78`). Bij een onbekende `kid` volgt hooguit elke 300e3 ms een nieuwe ophaalronde (`access.mjs:80`). Alleen een mislukte sleutelronde wordt gelogd, met een foutcode (`access.mjs:70-71`). De koppen `Cf-Access-Authenticated-User-Email` en het cookie worden niet gelezen (`access.mjs:6`; in `server.mjs:428-438` wordt alleen `cf-access-jwt-assertion` doorgegeven). Zonder identiteit antwoordt de server 401 of bij `onbereikbaar` 503 (`server.mjs:1496`).
- **Gegevens:** geen tabel; de sleutels staan in het geheugen van het proces (`access.mjs:63`).
- **Toets:** `toets.mjs:2752-2770` (blok Access-JWT: goed token, verkeerde `aud`, `alg` none, verlopen, zonder `sub`, gewijzigde claims).
- **Zekerheid:** `[gecontroleerd]`. Het gedrag van het ophalen bij een storing is alleen in de code gelezen, niet in de toets teruggezocht.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurAccessJwt` | `access.mjs:25` |
| `maakJwtCheck`, `ververs` | `access.mjs:62`, `access.mjs:64` |
| `maakAccessCheck` | `access.mjs:86` |

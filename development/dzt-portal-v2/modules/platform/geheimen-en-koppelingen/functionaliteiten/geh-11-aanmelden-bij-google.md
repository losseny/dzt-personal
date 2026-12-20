# GEH-11 Aanmelden bij Google en de toestemming bewaren

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een functie voor de sleutelscripts: zij opent de toestemming van Google in de browser, vangt de code op de eigen machine op en bewaart de gegevens voor latere tokens als geheim.
- **Stand in v1:** aan.
- **Wie:** wie een sleutelscript op de server draait; geen recht in de code.
- **Schermen:** geen scherm; de opdrachtregel en een browservenster.
- **Routes, functie of taak:** `meldAan({ clientId, clientSecret, scope, geheim })` (`drive.mjs:27-56`).
- **Regels:** Standaard de scope `drive.file` en het geheim `google-drive` (`drive.mjs:21`, `drive.mjs:24`, `drive.mjs:27`). De functie maakt een PKCE-paar met `S256` en een `state` (`drive.mjs:28-30`). Een tijdelijke server luistert op `127.0.0.1` op een vrije poort (`drive.mjs:32`, `drive.mjs:41-42`). Een ander pad dan `/` geeft 404 (`drive.mjs:34`). De terugkomst telt alleen met dezelfde `state` en een code; anders 400 en een fout (`drive.mjs:35-38`). De link wordt getoond en via `cmd /c start` geopend (`drive.mjs:45-46`), met `access_type` `offline` en `prompt` `consent` (`drive.mjs:43-44`). Zonder antwoord binnen 300.000 ms stopt het met `geen antwoord binnen 5 minuten` (`drive.mjs:48`). De code wordt ingewisseld bij `oauth2.googleapis.com/token` (`drive.mjs:22`, `drive.mjs:50-51`). Zonder `refresh_token` volgt een fout (`drive.mjs:53`). Bewaard wordt één JSON met `clientId`, `clientSecret` en `refreshToken` onder de opgegeven naam (`drive.mjs:54`). `agenda.mjs:257` gebruikt de functie ook (module vandaag-en-dag).
- **Gegevens:** het geheim met de opgegeven naam (zie [gegevens](../gegevens.md)); geen tabel.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meldAan` | `drive.mjs:27` |
| `SCOPE`, `TOKEN`, `GEHEIM` | `drive.mjs:21`, `drive.mjs:22`, `drive.mjs:24` |

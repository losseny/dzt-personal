# KPO-47 De upload in twee stappen

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor de team-koppeling, die per verzoek weinig neemt: stap 1 geeft een eenmalig adres op `mijn.`, daarop gaat de zip met een PUT, stap 2 maakt er de webversie van.
- **Stand in v1:** aan; geen flag.
- **Wie:** stap 1 zoals KPO-46 (`magWeb`, `webofferte/webofferte.mjs:259`); de PUT: wie het adres heeft; stap 2 alleen wie het adres vroeg (`webofferte/webofferte.mjs:272`).
- **Schermen:** geen scherm; de MCP-tools `offerte_webversie_voorbereiden` en `offerte_webversie_publiceren` (`urenmcp/mcp.mjs:1383`, `urenmcp/mcp.mjs:1389`, `urenmcp/mcp.mjs:1008-1029`).
- **Routes, functie of taak:** `POST /api/offertes/:id/webupload` (`webofferte/webofferte.mjs:258-268`); `PUT /webofferte-upload/<token>` vóór de identiteit (`server.mjs:1311-1314`, `webofferte/webofferte.mjs:230-249`); `POST /api/webuploads/:id/publiceer` (`webofferte/webofferte.mjs:270-278`).
- **Regels:** alleen bij een concept (`webofferte/webofferte.mjs:262`). Het token is 32 willekeurige bytes; in de database alleen de sha256; 15 minuten geldig (`webofferte/webofferte.mjs:30`, `webofferte/webofferte.mjs:263-265`). Een onbekend, verlopen of gebruikt token geeft 404 zonder de body te lezen (`webofferte/webofferte.mjs:232-235`). Te groot (meer dan 25 MB) geeft 413 na het weggooien van de rest (`webofferte/webofferte.mjs:236-241`). Eenmalig, ook bij twee PUTs tegelijk (`webofferte/webofferte.mjs:244-247`). De PUT valt onder een limiet per IP (`server.mjs:1312`). Stap 2 zonder ontvangen zip 409; al gepubliceerd geeft de bestaande versie (`webofferte/webofferte.mjs:273-274`). Een ontvangen zip en een gekoppelde versie veranderen nooit meer (`migraties/1253-webofferte-upload.sql:5`). Audit `offerte.webupload` (`webofferte/webofferte.mjs:266`).
- **Gegevens:** schrijft `offerte_web_upload` en via `publiceer` `offerte_web`, `offerte_web_bestand`.
- **Toets:** geen eigen kop gevonden in `webofferte/toets.mjs`; `urenmcp/toets.mjs:435` gebruikt `testBundel` `[onbekend]` wat die toets dekt.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/webupload'`, `upload`, `'POST /api/webuploads/:id/publiceer'` | `webofferte/webofferte.mjs:258`, `:230`, `:270` |
| `UPLOAD_PAD`, `UPLOAD_MINUTEN` | `webofferte/webofferte.mjs:30` |

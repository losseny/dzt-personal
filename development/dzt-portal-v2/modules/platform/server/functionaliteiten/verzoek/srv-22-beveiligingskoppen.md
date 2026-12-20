# SRV-22 Beveiligingskoppen op elk antwoord

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk antwoord dat via `stuur` of `schil` gaat krijgt een vaste set koppen.
- **Stand in v1:** aan.
- **Wie:** geldt voor elk antwoord.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `KOPPEN` (`server.mjs:1179-1186`), `stuur` (`server.mjs:1278-1281`).
- **Regels:**
  - `x-frame-options: DENY`, `x-content-type-options: nosniff`, `referrer-policy: same-origin`, `cache-control: private, no-store` (`server.mjs:1180`).
  - `strict-transport-security: max-age=31536000` en een `permissions-policy` die usb, bluetooth, payment, serial en hid uitzet (`server.mjs:1182`).
  - `content-security-policy`: `default-src 'self'`; stijl ook inline; lettertypen alleen eigen; beelden eigen, `data:` en één extern adres voor thumbnails; media eigen en `blob:`; geen frames, geen objecten; `base-uri` en `form-action` alleen eigen (`server.mjs:1185`).
  - Een bestand als antwoord van een route (bijvoorbeeld een PDF) krijgt geen CSP maar wel `nosniff`, `referrer-policy` en `cache-control` (`server.mjs:1639-1643`).
  - De doorverwijzing van de Google-login en van een route met `redirect` zetten eigen koppen zonder `KOPPEN` (`server.mjs:1413`, `server.mjs:1638`).
  - De modules die zelf antwoorden (webofferte, content) krijgen `KOPPEN` mee (`server.mjs:1313`, `server.mjs:1547`, `server.mjs:1593`).
- **Gegevens:** geen.
- **Toets:** `toets.mjs:1467` (een PDF heeft geen CSP).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `KOPPEN` | `server.mjs:1179` |
| `stuur` | `server.mjs:1278` |

# IDT-06 De eigen sessie

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na inloggen met Google herkent de server het toestel aan een cookie. De sessie schuift mee zolang hij gebruikt wordt, tot een vaste uiterste datum.
- **Stand in v1:** aan op `app.` en `uren.` en lokaal; op `learning.`, `service.`, `projecten.`, `sales.`, `portal.` en `mijn.` telt deze sessie niet (`server.mjs:1485-1486`).
- **Wie:** wie met Google is ingelogd.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `sessie` (`google-login.mjs:93-103`), aangeroepen voor `wie` (`server.mjs:1486`); het account op id (`server.mjs:513-514`).
- **Regels:** Het cookie heet `__Host-dzt_sessie` via https en `dzt_sessie` lokaal (`google-login.mjs:32`), met `HttpOnly`, `SameSite=Lax`, `Path=/` en via https `Secure` (`google-login.mjs:33-34`). De waarde is 32 willekeurige bytes; in de database staat alleen de SHA-256 (`google-login.mjs:20`, `google-login.mjs:82-85`). Een sessie verloopt 30 dagen na het laatste gebruik en uiterlijk 90 dagen na het maken (`google-login.mjs:84`, `google-login.mjs:101`); het cookie krijgt `Max-Age` van 90 dagen (`google-login.mjs:88`). Verlengen gebeurt hooguit eens per 5 minuten (`google-login.mjs:98`, `google-login.mjs:101`). Een cookie langer dan 100 tekens telt niet (`google-login.mjs:95`). Alleen sessies met `adres IS NULL` tellen; een sessie met een adres hoort bij een andere login (`google-login.mjs:96-99`, `migraties/1213-klant-login.sql:21-23`). De sessie gaat voor Access: is er een geldige sessie, dan wordt de JWT niet bekeken (`server.mjs:1486`). `ik.sessie` is dan `true` (`server.mjs:522`). Bij de sessie worden het IP en de eerste 200 tekens van de `user-agent` bewaard (`google-login.mjs:85`).
- **Gegevens:** leest en schrijft `sessie`; leest `gebruiker`.
- **Toets:** `toets.mjs:2771-2890` (uitloggen, verlopen, resetten en inactief zetten loggen overal uit).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sessie`, `sessieNaam`, `koek`, `koekjes` | `google-login.mjs:93`, `google-login.mjs:32`, `google-login.mjs:33`, `google-login.mjs:22` |
| De volgorde sessie dan Access | `server.mjs:1486` |
| De tabel `sessie` | `migraties/401-google-login.sql:8-18` |

# KPO-43 De DZT-login als uitgever voor andere apps

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een andere app stuurt de gebruiker naar `/aanmelden?app=<id>&state=<...>`. Na het aanmelden (of meteen met een sessie) krijgt die app een ondertekend bewijs op zijn vaste terugadres. Ook het team kan zo een login hebben, maar Mijn DZT blijft alleen voor klanten.
- **Stand in v1:** achter de flag `klantportaal` (`server.mjs:1367`); de eerste app staat in `migraties/1215-login-apps.sql:26-27`.
- **Wie:** een account met toegang tot die app (`klantportaal/login.mjs:642-644`).
- **Schermen:** `/aanmelden` (`server.mjs:1354`, `klantportaal/login.js:189-192`, `klantportaal/login.js:215`).
- **Routes, functie of taak:** `POST /auth/klant/app` (`server.mjs:1361`), `uitgeven` (`klantportaal/login.mjs:637-652`); `GET /.well-known/dzt-login.json`, `jwks` (`server.mjs:1355`, `klantportaal/login.mjs:655`); het sleutelpaar `sleutel` (`klantportaal/login.mjs:180-192`); `npm run login` voor de toegang (KPO-32).
- **Regels:** het bewijs is een JWT met EdDSA, 60 seconden geldig, met `iss`, `aud`, `sub`, `email`, `jti` en de `state` van de app (`klantportaal/login.mjs:109`, `klantportaal/login.mjs:645-649`). Het terugadres komt uit `login_app`, nooit uit het verzoek (`klantportaal/login.mjs:633-635`, `klantportaal/login.mjs:642-643`). `app` 2 tot 40 tekens, `state` 16 tot 128 tekens (`klantportaal/login.mjs:639-641`). Het sleutelpaar wordt één keer gemaakt; de privésleutel staat alleen versleuteld in `login_sleutel` (`klantportaal/login.mjs:179-192`). De publieke sleutel staat 300 seconden in de cache (`server.mjs:1355`). Audit `klantlogin.app` (`klantportaal/login.mjs:650`).
- **Gegevens:** leest `login_app`, `login_app_toegang`; schrijft en leest `login_sleutel`; `audit_event`.
- **Toets:** `klantportaal/toets-login.mjs:280`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uitgeven`, `jwks`, `sleutel` | `klantportaal/login.mjs:637`, `:655`, `:181` |
| `naarApp` | `klantportaal/login.js:192` |

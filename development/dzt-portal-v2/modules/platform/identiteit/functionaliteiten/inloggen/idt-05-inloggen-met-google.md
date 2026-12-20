# IDT-05 Inloggen met Google

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie geen sessie heeft, logt in met zijn Google-account van het eigen Workspace-domein. Na de terugkeer van Google staat er een sessie op het toestel.
- **Stand in v1:** aan op `app.` en `uren.` en lokaal; op de andere adressen bestaan de paden onder `/auth/` niet (`server.mjs:1333`, `server.mjs:1339`, `server.mjs:1342`, `server.mjs:1404`). Zonder het geheim `google-web` antwoordt de start met de melding dat inloggen niet is ingericht (`google-login.mjs:43`, `server.mjs:1420`).
- **Wie:** iedereen met een actief account en een Google-account in het domein uit `DOMEIN` (`google-login.mjs:16`).
- **Schermen:** de inlogpagina (IDT-08) met de knop Inloggen met Google (`login.html:35`).
- **Routes, functie of taak:** `GET /auth/google` en `GET /auth/google/terug` (`server.mjs:1406-1421`); `start` (`google-login.mjs:47-54`) en `terug` (`google-login.mjs:57-90`).
- **Regels:** De routes lopen voor de identiteit (`server.mjs:1405-1406`). De start maakt `state`, `nonce` en een PKCE-verifier en zet ze in het cookie `dzt_login` op het pad `/auth/google` met `Max-Age=600` (`google-login.mjs:17-18`, `google-login.mjs:49-53`). De aanvraag aan Google heeft de scope `openid email`, `hd` gelijk aan het domein en `prompt=select_account` (`google-login.mjs:50-52`). Bij terugkeer moet `state` gelijk zijn aan het cookie (`google-login.mjs:59-60`) en moet er een `code` zijn zonder `error` (`google-login.mjs:61`). De code wordt ingewisseld met een tijdslimiet van 20000 ms (`google-login.mjs:63-65`). Het `id_token` wordt gekeurd zoals een Access-JWT met de sleutels van Google en de `clientId` als `aud` (`google-login.mjs:39-42`, `google-login.mjs:68`). Daarna moeten `nonce`, `email_verified`, `hd` en het domein van het adres kloppen (`google-login.mjs:71`). Het account wordt gezocht op `google_subject`; bij de eerste keer wordt gekoppeld op e-mail, alleen als het account nog geen `google_subject` heeft (`google-login.mjs:76-79`). Een onbekend of inactief account geeft 403 (`google-login.mjs:81`). De terugkeer-URL is het adres waaronder de gebruiker de server ziet: `https://` met de host op `app.` en `uren.` en anders het lokale adres (`server.mjs:1318`). Een fout wordt een vaste code achter `/?login=` (`server.mjs:1420`). Audit: `gebruiker.google_gekoppeld` (`google-login.mjs:79`) en `sessie.ingelogd` met `via: google` (`google-login.mjs:86`). Er wordt niets gelogd behalve een fout die geen `Fout` is, met alleen code of bericht (`server.mjs:1419`).
- **Gegevens:** schrijft `gebruiker.google_subject`, `sessie` en `audit_event`; leest `gebruiker`.
- **Toets:** `toets.mjs:2771-2890` (start, weigeren bij verkeerde state, ander domein, niet geverifieerd, verkeerde nonce of aud, onbekend of inactief account).
- **Zekerheid:** `[gecontroleerd]`. Welke redirect-URI's bij Google zijn ingesteld is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakGoogleLogin`, `start`, `terug` | `google-login.mjs:37`, `google-login.mjs:47`, `google-login.mjs:57` |
| De routes onder `/auth/` | `server.mjs:1406` |
| `basis`, `veilig` | `server.mjs:1318-1319` |
| De inrichting bij de start | `server.mjs:1739` |

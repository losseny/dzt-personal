# CHT-23 Dringend bij een collega in focus

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie een collega in focus schrijft, kan na zijn bericht op Dringend tikken; de collega krijgt dan toch één push, hooguit één per afzender per focusblok.
- **Stand in v1:** achter de flag `teambord` (false), via `focusVan` (CHT-22). De push zelf hangt af van de VAPID-sleutel en de stille uren (`teambord/routes.mjs:137-138`).
- **Wie:** lid van een gesprek met één collega die in focus zit.
- **Schermen:** de knop Dringend in de focusregel van het gesprek (`werk/scherm.js:4676-4681`).
- **Routes, functie of taak:** `POST /api/chat/:id` met `{ dringend: true }` (`chat/routes.mjs:286-287`) roept `dringend` aan (`teambord/routes.mjs:125-149`).
- **Regels:**
  - Zonder teambord-routes 404; in een groep 400 (`chat/routes.mjs:287`, `teambord/routes.mjs:127`).
  - De collega moet nu in focus zijn, anders 409 "Je collega zit niet in focus; je bericht komt gewoon aan" (`teambord/routes.mjs:128-129`).
  - Bij een focusblok uit de agenda maakt Dringend een rij met `bron` `agenda`, zodat de grens telt en er na afloop een samenvatting komt (`teambord/routes.mjs:130-132`).
  - De afzender komt in de lijst `dringend` van die rij; staat hij er al, dan 409 met de tijd waarop de collega het bericht ziet (`teambord/routes.mjs:133-135`).
  - De grens wordt vastgelegd voordat de push gaat: ook zonder sleutel (`geen_sleutel`) of in de stille uren (`stil`) telt de tik (`teambord/routes.mjs:133-138`).
  - Stille uren: voor 08:00 of vanaf 20:00 (`push.mjs:16`, `push.mjs:101`).
  - De push gaat naar elk werktoestel van de collega dat niet verlopen is, met titel `DZT Chat`, de vaste regel "Dringend bericht van <voornaam>" en de link naar het gesprek; nooit de tekst (`teambord/routes.mjs:139-145`). Een verlopen toestel wordt gemarkeerd (`teambord/routes.mjs:146`).
  - Antwoord `stand`: `geen_sleutel`, `stil`, `geen_toestel`, `aangenomen` of de stand van het eerste toestel (`teambord/routes.mjs:137-138`, `teambord/routes.mjs:148`).
  - De route kijkt niet of de afzender eerst een bericht stuurde; dat doet alleen het scherm (`chat/routes.mjs:287`, `werk/scherm.js:4677`).
  - De link in de push gebruikt het vaste adres `PORTAAL_URL` (`teambord/routes.mjs:31`, `teambord/routes.mjs:144`).
- **Gegevens:** schrijft `teambord_modus` (ook de rij van de collega), `push_toestel.verlopen`; leest `push_toestel`, `app_users`.
- **Toets:** `teambord/toets.mjs:93`, `teambord/toets.mjs:101` (focus uit de agenda), `teambord/toets.mjs:109` (niet in focus).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dringend` | `teambord/routes.mjs:126` |
| Dringend in de chatroute | `chat/routes.mjs:287` |
| `stilUur`, `stuurPush` | `push.mjs:101`, `push.mjs:70` |

# ACH-28 Eén pushbericht versturen naar één toestel

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de module versleutelt een melding (titel, regel, link, tag en hooguit twee knoppen) voor één toestel en stuurt haar naar de pushdienst van de browser van dat toestel. Het antwoord is een stand: `aangenomen`, `verlopen`, `onbekend` of `mislukt`.
- **Stand in v1:** aan als functie; werkt alleen met VAPID-sleutels (ACH-30). Elke aanroeper heeft een eigen vlag of beleid (zie [koppelingen](../../koppelingen/andere-modules.md)).
- **Wie:** geen gebruiker; de rondes en routes van andere modules.
- **Schermen:** geen scherm in deze module; de melding wordt getoond door de servicewerker van de schil die het toestel aanmeldde (`sw.js:88-99`).
- **Routes, functie of taak:** geen route; `stuurPush({ toestel, vapid, contact, titel, regel, url, tag, acties, nuMs, timeoutMs })` (`push.mjs:70-85`), `versleutel` (`push.mjs:44-56`), `vapidKop` (`push.mjs:36-42`), `gevolgVanPush` (`push.mjs:58-64`). Bestanden die `stuurPush` importeren: `notitie-dossier.mjs:34`, `groei/rapport.mjs:14`, `locatie/herinnering.mjs:15`, `seizoen/push.mjs:10`, `fit/coach.mjs:15`, `mail/stil.mjs:20`, `learning/push.mjs:12`, `teambord/routes.mjs:21`, `urenapp/herinnering.mjs:13`, `kantoor/motor.mjs:39`, `meldingen/bundel.mjs:24`, `werk/projecten.mjs:25`, `werk/push.mjs:13`, `werk/escalatie.mjs:23`, `server.mjs:69`.
- **Regels:**
  - De inhoud is JSON met `titel`, `regel`, `url` (zonder waarde `/`), `tag` en `acties` (hooguit de eerste twee) (`push.mjs:73`).
  - Versleuteling volgens `aes128gcm` met een blokgrootte van 4096 en de afsluiter `0x02`; alleen `node:crypto` (`push.mjs:11`, `push.mjs:44-56`).
  - De VAPID-kop is een JWT met `ES256`, met als `aud` de oorsprong van het endpoint, een geldigheid van 12 uur en als `sub` het contactadres met `mailto:` (`push.mjs:36-42`).
  - Het verzoek is een `POST` naar het endpoint met `TTL: 3600` en `Urgency: high`, met een time-out van standaard `20_000` milliseconden (`push.mjs:70`, `push.mjs:81-82`).
  - Status 200, 201 of 202 is `aangenomen`; 404 of 410 is `verlopen`; 429, 500 of hoger, geen status of een fout van het verzoek is `onbekend`; al het andere is `mislukt` (`push.mjs:58-64`, `push.mjs:84`).
  - Mislukt het versleutelen of het maken van de kop, dan komt alleen `push_versleutel_fout` met een code in het log en is de stand `mislukt` (`push.mjs:75-79`).
  - De functie probeert niets opnieuw en schrijft niets in de database; het bijwerken van `verlopen` en `laatst_ok` op het toestel doet elke aanroeper zelf (`push.mjs:70-85`; bijvoorbeeld `push.mjs:158-159`).
  - De tekst van de melding komt niet in het antwoord en niet in het log (`push.mjs:83-84`).
- **Gegevens:** geen tabel in deze functie.
- **Toets:** `mail/toets.mjs:1032-1036` (versleuteling), `mail/toets.mjs:1092-1095` (verzending naar een nagemaakte pushdienst).
- **Zekerheid:** `[gecontroleerd]` voor `push.mjs`. De aanroepers zijn alleen op hun import gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stuurPush`, `versleutel`, `vapidKop`, `gevolgVanPush` | `push.mjs:70`, `push.mjs:44`, `push.mjs:36`, `push.mjs:58` |
| Het tonen van de melding | `sw.js:88` |

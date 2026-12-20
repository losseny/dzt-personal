# ACH-32 Push bij een vraag aan jou in de mail

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie een eigen toestel heeft aangemeld, krijgt een melding als de weging van de mail een vraag aan hem vond in een gesprek dat hij nog niet las en dat niet klaar is. Eén melding per gesprek, per versie van het gesprek en per persoon.
- **Stand in v1:** achter de vlag `cc.push.vraag`, beginwaarde uit (`migraties/117-push-vraag.sql:24-25`, `push.mjs:118`). De server roept de ronde aan met `zonderEigenaar: true`: de eigenaar krijgt deze melding dan nooit (`server.mjs:1907`, `push.mjs:120`, `push.mjs:143-144`).
- **Wie:** elke gebruiker met de rol `editor` op de mailbox van het gesprek en een toestel dat niet verlopen is (`push.mjs:127`, `push.mjs:141`).
- **Schermen:** geen scherm; de melding opent het gesprek in Command (`push.mjs:156`).
- **Routes, functie of taak:** geen route; `pushRonde(db, { vapid, contact, eigenaar, zonderEigenaar, stuur, nu })` (`push.mjs:117-166`), aangeroepen als stap van de taak `mail-weging` met interval `60_000` (`server.mjs:1896`, `server.mjs:1907`).
- **Regels:**
  - Zonder VAPID-sleutels of met de vlag uit: `uit`. In de stille uren: `stil` (`push.mjs:118-119`).
  - Staan er vandaag (Nederlandse tijd) al 12 of meer rijen in `push_bericht`, dan `budget_op`. De telling is over alle personen en alle soorten samen (`push.mjs:16`, `push.mjs:121-123`).
  - Per ronde hooguit 3 gesprekken, en niet meer dan wat er van de 12 over is (`push.mjs:16`, `push.mjs:145`).
  - Een gesprek telt als: de weging een vraag heeft, niet als prive is gemarkeerd, niet vergeten is, hooguit 12 uur oud is en bij de huidige versie van het gesprek hoort (`push.mjs:126`, `push.mjs:132`).
  - Niet als het gesprek voor die persoon in de bak `spam` zit of klaar is, als het laatste binnengekomen bericht door hem gelezen is, als het in Gmail niet meer ongelezen is, als er daarna een uitgaand bericht is of als de mailbox alleen in Cc staat (`push.mjs:133-139`).
  - Niet als er voor die persoon, dat gesprek en die versie al een rij in `push_bericht` is (`push.mjs:140`).
  - In de rust of met `zonderEigenaar` valt de gebruiker met het e-mailadres van de eigenaar af; er wordt dan niets vastgelegd (`push.mjs:120`, `push.mjs:142-144`).
  - Eerst komt de rij in `push_bericht` met de stand `bezig`, daarna pas het versturen. Bestond de rij al, dan wordt het gesprek overgeslagen (`push.mjs:148-151`).
  - De titel is "Vraag van" met de naam of het adres van de afzender, ingekort tot 60 tekens; de regel is de vraag, ingekort tot 120 tekens; de tag is `vraag-<gesprek>` (`push.mjs:99`, `push.mjs:152`, `push.mjs:155-156`).
  - De melding gaat naar alle toestellen van die persoon die niet verlopen zijn, ongeacht in welke app het toestel is aangemeld (`push.mjs:154`, commentaar `push.mjs:17-19`).
  - Een toestel met de stand `verlopen` krijgt `verlopen = now()`; met `aangenomen` krijgt het `laatst_ok = now()` (`push.mjs:158-159`).
  - De stand van het bericht is de eerste van `aangenomen`, `onbekend`, `verlopen`, `mislukt` die bij een toestel voorkwam (`push.mjs:161-162`).
  - Een bericht met de stand `onbekend` of `mislukt` wordt niet opnieuw gestuurd: de rij bestaat al (`push.mjs:140`, `push.mjs:148-151`).
  - Het antwoord is `{ status: 'ok', ...tellingen per stand }` of `{ status: 'niets' }` (`push.mjs:165`).
- **Gegevens:** schrijft `push_bericht`, `push_toestel` (`verlopen`, `laatst_ok`); leest `feature_flag`, `mail_weging`, `mail_threads`, `mailbox_grants`, `mailboxes`, `mail_messages`, `mail_bak`, `mail_read_receipts`, `push_toestel`, `app_users`, `gebruiker`.
- **Toets:** `mail/toets.mjs:1032-1095`, `locatie/toets.mjs:249-252`.
- **Zekerheid:** `[gecontroleerd]` voor `push.mjs`; de toetsblokken zijn alleen op hun kop gelezen. Of de vlag in productie aan staat is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `pushRonde` | `push.mjs:117` |
| De vraag naar de gesprekken | `push.mjs:124-145` |
| De aanroep in de ronde `mail-weging` | `server.mjs:1907-1908` |
| `PER_RONDE`, `DAG_MAX` | `push.mjs:16` |

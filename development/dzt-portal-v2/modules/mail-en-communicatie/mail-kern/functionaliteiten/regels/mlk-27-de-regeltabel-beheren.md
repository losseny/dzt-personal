# MLK-27 De regeltabel beheren

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de beheerder zet zelf regels "als dit, dan dat" voor mail: op Aan of Cc, het domein of adres van de afzender, een woord in het onderwerp en wel of geen pdf. Uitkomst factuur, order, offerteaanvraag, dossier of info. Per regel de stand aan, schaduw of uit, de volgorde, de treffers van de laatste 30 dagen en bij schaduw wat het model vond. Daaronder de meting van het afzendergeheugen.
- **Stand in v1:** aan voor beheren (`mail/regeltabel.mjs:89-148`). Een nieuwe regel begint in de schaduw (`migraties/1041-mail-regeltabel.sql:15`, `app.js:3076`). Het toepassen in de weegronde gebeurt in `mail/weging.mjs` (module mail-weging-en-concepten). `[gecontroleerd]`.
- **Wie:** `mail.beheer` voor elke route (`mail/regeltabel.mjs:90`).
- **Schermen:** Command `#regels`, onder Meer (`app.js:3060-3100`, `app.js:368`).
- **Routes, functie of taak:** `GET /api/mailregels` (`mail/regeltabel.mjs:109`); `POST /api/mailregels` (`mail/regeltabel.mjs:110-120`); `POST /api/mailregels/:id/stand` (`mail/regeltabel.mjs:121-127`); `POST /api/mailregelvolgorde` (`mail/regeltabel.mjs:129-139`); `DELETE /api/mailregels/:id` (`mail/regeltabel.mjs:141-146`); ingehangen in `server.mjs:925`. De pure functies `regelPast`, `eersteRegel`, `wegingVanRegel`, `vanLeverancier`, `regelZin`, `keurRegel`, `leesRegels` (`mail/regeltabel.mjs:23-83`).
- **Regels:** naam verplicht, hooguit 80 tekens; minstens één voorwaarde; `bijlage` alleen `pdf` of `geen`; adressen moeten een e-mailadres zijn; het domein een domeinnaam; het woord 2 tot 80 tekens (`mail/regeltabel.mjs:69-81`). Alle ingevulde voorwaarden moeten waar zijn; zonder bekende bijlagen past een bijlagevoorwaarde nooit (`mail/regeltabel.mjs:20-36`). De eerste passende regel die niet uit staat wint, op volgorde en dan id (`mail/regeltabel.mjs:38-40`). Een regel met stand aan geeft een weging zonder model: nooit spam, nooit urgent, privé alleen via de vaste privétoets, werk alleen bij factuur, order of offerteaanvraag (`mail/regeltabel.mjs:42-53`). Volgorde opslaan vraagt alle regels, elk één keer, hooguit 200 (`mail/regeltabel.mjs:131-136`). Een nieuwe regel krijgt volgorde hoogste plus 10 (`mail/regeltabel.mjs:115-116`). Verwijderen haalt regel en treffers weg; eerdere wegingen blijven (`mail/regeltabel.mjs:140-143`). Audit `mail.regel.maak`, `mail.regel.stand`, `mail.regel.volgorde`, `mail.regel.weg` met alleen id's en codes (`mail/regeltabel.mjs:118`, `mail/regeltabel.mjs:125`, `mail/regeltabel.mjs:137`, `mail/regeltabel.mjs:144`). De lijst toont ook de stand van de vlaggen `mail.afzender` en `mail.afzender.live` met tellingen uit `mail_afzender_schaduw` (`mail/regeltabel.mjs:98-107`).
- **Gegevens:** schrijft `mail_regel`, `audit_event`; leest `mail_regel_treffer`, `mail_weging`, `feature_flag`, `mail_afzender_schaduw`, `mail_bak`, `mail_weging_dag`.
- **Toets:** `mail/toets.mjs:3440` (regeltabel), `mail/toets.mjs:3521` (afzendergeheugen).
- **Zekerheid:** `[gecontroleerd]`. `audit` uit `hulp.mjs` schrijft in `audit_event` (`hulp.mjs:18-19`), niet in `audit_events` van het mailpakket.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakMailregelRoutes`, `keurRegel`, `regelPast`, `eersteRegel`, `wegingVanRegel` | `mail/regeltabel.mjs:89`, `mail/regeltabel.mjs:69`, `mail/regeltabel.mjs:23`, `mail/regeltabel.mjs:39`, `mail/regeltabel.mjs:46` |
| `toonRegels` | `app.js:3063` |

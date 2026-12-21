# MLK-34 De werklijst lezen

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één scherm met het vangnet, een korte brief van "de secretaris" in code, Nog niet beoordeeld (met per mail de reden), drie lijsten Doen, Beantwoorden en Documenteren met kaarten per relatie, wat goedgekeurd is maar nog verstuurd moet worden, Je wacht op, veel contact deze week en de dichte dagen van het werkblok. Een Focus-knop zet alles urgent en alle antwoorden in één lijst Nu.
- **Stand in v1:** de route is aan (`mail/routes.mjs:657`). Als standaardscherm onder `#mail` achter de flag `mail.werklijst` (false, `migraties/122-mail-werkitem.sql:24`): staat hij uit, dan opent `#mail` de lijst en toont de werklijst een melding "in de schaduw" (`app.js:6167`, `app.js:6219`). `#werk` opent hem altijd (`app.js:368`). `[gecontroleerd]`.
- **Wie:** wie een grant heeft; de werkitems komen uit de weging (module mail-weging-en-concepten) of uit eigen indelen (MLK-35).
- **Schermen:** Command `#werk` en `#mail` (`app.js:6164-6231`); menu-item Mailwerklijst (`app.js:533`).
- **Routes, functie of taak:** `GET /api/v1/werklijst` (`mail/routes.mjs:657`); `werklijst` (`mail/werklijst.mjs:323-377`); `itemsVan`, `itemVorm` (`mail/werklijst.mjs:165-209`); de pure regels van het scherm in `globalThis.werklijst` (`mailweergave.js:181-540`).
- **Regels:** eerst `volgVerstuurd` (MLK-42) (`mail/werklijst.mjs:324`). Gesprekken met een inkomend bericht van de laatste `NOG_DAGEN` (14) dagen of met een open werkitem (`mail/werklijst.mjs:34`, `mail/werklijst.mjs:326-327`). Een open werkitem blijft staan tot het af is, ook na een nieuw bericht (`mail/werklijst.mjs:9-10`). Afspraken worden in de eigen agenda opgezocht; een leesfout geeft `null` (`mail/werklijst.mjs:333-335`, `mail/werklijst.mjs:245-273`). Een stille klantzaak krijgt `stil` (`mail/werklijst.mjs:336-338`). Monitoringmails vallen weg als de storingen in Service aan staan (`mail/werklijst.mjs:339-345`). De reden van Nog niet beoordeeld: `jij_terug`, `nog_niet_bekeken`, `te_oud`, `budget_op`, `wacht_op_weging`, `oude_weging`, `vraag_niet_aan_jou`, `geen_werk` (`mail/werklijst.mjs:346-356`, `mailweergave.js:498-507`). Lijsten gesorteerd op urgent, dan ontvangst (`mail/werklijst.mjs:358`). De brief is code, geen model (`mailweergave.js:462-492`). Het scherm kijkt elke 15 s opnieuw zolang een concept of herinnering gemaakt wordt (`app.js:6237-6261`).
- **Gegevens:** leest onder meer `mail_werkitem`, `mail_actie`, `mail_actie_beleid`, `mail_drafts`, `mail_concept_opdracht`, `mail_weging_dag`, `keten_mail`, `app_users`, `feature_flag`; schrijft via MLK-42.
- **Toets:** `mail/toets.mjs:1635` en `mail/toets.mjs:1718` (werklijst stap 4), `mail/toets.mjs:2088`; `werklijst-toets.mjs` voor `globalThis.werklijst` (vanuit `toets.mjs:3029`).
- **Zekerheid:** `[gecontroleerd]` voor de route en het scherm; `stilleZaken`, `planblokDagen`, `werkblokkenPerGesprek`, `wachtLijst` en `meldingUit` staan in niet gelezen bestanden.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werklijst`, `itemsVan`, `itemVorm`, `agendaStanden`, `NOG_DAGEN` | `mail/werklijst.mjs:323`, `mail/werklijst.mjs:165`, `mail/werklijst.mjs:195`, `mail/werklijst.mjs:245`, `mail/werklijst.mjs:34` |
| `globalThis.werklijst` (`kaartActies`, `brief`, `focusLijst`, `perRelatie`) | `mailweergave.js:538`, `mailweergave.js:430`, `mailweergave.js:466`, `mailweergave.js:198`, `mailweergave.js:202` |
| `toonWerk`, `werkKaart`, `volgConcept` (scherm) | `app.js:6164`, `app.js:5802`, `app.js:6237` |

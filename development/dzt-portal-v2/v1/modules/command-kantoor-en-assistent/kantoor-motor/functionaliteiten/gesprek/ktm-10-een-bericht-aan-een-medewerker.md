# KTM-10 Een bericht aan een medewerker

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar typt of spreekt een bericht in bij een medewerker. De server zet het bericht en de vraag in de wachtrij; de motor laat het model antwoorden in de rol van die medewerker, met zijn bureau als context, zijn vaste kennis en zijn lessen. Het antwoord mag een voorstel dragen (KTM-15).
- **Stand in v1:** aan; het antwoord komt alleen met `kantoor.motor` aan (`kantoor/motor.mjs:1192`; beginwaarde false, `migraties/201-kantoor.sql:61`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** het gesprek per medewerker (`gesprek`, `app.js:10546-10562`), met de microfoon `kantoorMicrofoon` (`app.js:9988`); ook het Chief-gesprek op Vandaag (module Vandaag en dag, `app.js:6781`).
- **Routes, functie of taak:** `POST /api/kantoor {medewerker, tekst}` (`kantoor/routes.mjs:605-701`); de motor `kantoorTik` (`kantoor/motor.mjs:812-1025`); de prompt `chatPrompt` (`kantoor/motor.mjs:286-337`).
- **Regels:** een bericht is 1 tot `MAX_VRAAG` = 1000 tekens (`kantoor/kern.mjs:228`, `kantoor/routes.mjs:605`). De context komt altijd van de server, nooit uit het verzoek (`kantoor/routes.mjs:667-684`). Chief krijgt alle meldingen van het team, de anderen hun eigen bureau (`kantoor/routes.mjs:669-671`); hooguit `MAX_CONTEXT` = 25 items, bij Chief `MAX_CONTEXT_CHEF` = 80 (`kantoor/kern.mjs:228`, `kantoor/routes.mjs:674`). Wat de eigenaar noemt (een ticketsleutel, een naam, woorden) gaat voor (`kiesContext`, `kantoor/kern.mjs:163-177`). Bij support, projectleider en Chief wordt een genoemd ticket dat op geen bureau staat los opgezocht, hooguit drie sleutels of drie woorden (`kantoor/routes.mjs:673`, `kantoor/bronnen.mjs:496-531`). De vaste kennis komt uit `kantoor-kennis/<id>.md` naast `package.json`, buiten git, hooguit 4000 tekens, elke keer opnieuw gelezen (`kantoor/motor.mjs:47`, `kantoor/motor.mjs:50-56`). De geschiedenis is hooguit 8 berichten, zonder privé-berichten, bij een zaak alleen over die zaak (`kantoor/kern.mjs:228`, `kantoor/motor.mjs:378-381`). Elke medewerker heeft een eigen toon (`KANTOOR`, `kantoor/kern.mjs:13-32`). Het antwoord is hooguit `MAX_ANTWOORD` = 900 tekens (`kantoor/kern.mjs:228`, `kantoor/motor.mjs:335`). Een getal in het antwoord dat niet in de context, de vraag, de kennis of de prompt staat: die zin valt weg (`kantoor/motor.mjs:956-961`, `stripZinnen`, `kantoor/kern.mjs:422-428`). Mislukt het model, dan na 2 minuten opnieuw, hooguit 3 pogingen, daarna een vaste zin (`kantoor/motor.mjs:47`, `kantoor/motor.mjs:928-941`).
- **Gegevens:** schrijft `kantoor_bericht`, `kantoor_open`, `kantoor_teller`; leest `kantoor_recht`, `kantoor_les` en de bronnen (KTM-02).
- **Toets:** `kantoor/toets.mjs:353`, `kantoor/toets.mjs:361`, `kantoor/toets.mjs:373`, `kantoor/toets.mjs:378`, `kantoor/toets.mjs:851`, `kantoor/toets.mjs:1209`.
- **Zekerheid:** `[gecontroleerd]`; de inhoud van `kantoor-kennis/` staat buiten de repo `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/kantoor'`, `kantoorTik`, `chatPrompt`, `kiesContext`, `leesKennis`, `geschiedenis`, `REGELS` | `kantoor/routes.mjs:495`, `kantoor/motor.mjs:812`, `kantoor/motor.mjs:286`, `kantoor/kern.mjs:163`, `kantoor/motor.mjs:51`, `kantoor/motor.mjs:378`, `kantoor/motor.mjs:209` |

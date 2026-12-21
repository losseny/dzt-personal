# KTM-14 Eén gesprek licht lezen

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de laatste berichten van één gesprek, voor het gesprek op Vandaag en de telefoon. In het gesprek met Chief staan ook de opdrachten die Chief uitzette met alles wat de collega erop zei, de open voorstellen van de secretaris en wat de eigenaar bij een voorstel liet aanpassen.
- **Stand in v1:** aan. `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** het Chief-gesprek op Vandaag (`app.js:6732`, `app.js:6823`; module Vandaag en dag); `GET /api/kantoor` leest ook `volgende/volgende.mjs:40` en het portaal (`portaal/portaal.js:166`, `portaal/portaal.js:2067`).
- **Routes, functie of taak:** `GET /api/kantoor?gesprek=<medewerker>` (`kantoor/routes.mjs:364-416`).
- **Regels:** hooguit 40 berichten, nieuwste onderaan (`kantoor/routes.mjs:367-368`). Bij Chief: de opdrachten `<vraag>-d<i>` en de reacties erop, met de naam van de collega; de terugmelding `-terug` valt dan weg (`kantoor/routes.mjs:374-408`). Open voorstellen van de secretaris van de laatste 7 dagen, hooguit 20, zonder Klaar en zonder wat op Open rust (`kantoor/routes.mjs:386-393`); bij een melding uit code de zin van de rij op Open (`kantoor/routes.mjs:394-401`, `rijBij` `kantoor/routes.mjs:326-330`). Aanpassen-vragen `<voorstel>-aanpas<8>` en hun antwoord (`kantoor/routes.mjs:402-407`). `team` noemt wie nog aan een opdracht werkt, zodat de app blijft peilen (`kantoor/routes.mjs:410-411`). `velden` gaat mee voor Aanpassen (`kantoor/routes.mjs:414-415`).
- **Gegevens:** leest `kantoor_bericht`, `kantoor_open`, `open_rust`, `mail_drafts`.
- **Toets:** `kantoor/toets.mjs:736-790`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| tak `?gesprek`, `rijBij`, `metStand`, `bezigLijst` | `kantoor/routes.mjs:364`, `kantoor/routes.mjs:326`, `kantoor/routes.mjs:121`, `kantoor/routes.mjs:119` |

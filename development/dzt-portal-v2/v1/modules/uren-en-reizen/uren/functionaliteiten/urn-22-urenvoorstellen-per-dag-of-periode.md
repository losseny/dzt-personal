# URN-22 Urenvoorstellen per dag of periode

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst voorstellen voor uren: afspraken uit de agenda, voor één dag ook werk zonder tijd uit de eigen mail en uit tickets, de afgevinkte taken uit het dagplan van Learning en (achter een vlag) een reisvraag.
- **Stand in v1:** aan; geen flag in de code van de route (`uren.mjs:958-966`). Alleen het onderdeel reisvraag staat achter de flag `uren.reisvraag`, beginwaarde false (`migraties/1155-uren-reisvraag.sql:5-6`, `uren.mjs:413`; zie URN-24). Van de schermen zijn Command `#uren` en `open` doorgestuurd (`app.js:117`, `app.js:121`, `app.js:389-390`, `app.js:129-143`). `[gecontroleerd]`.
- **Wie:** `uur.eigen`.
- **Schermen:** Command: de strook in het urenvenster (`app.js:1017-1037`), het blad met alle voorstellen (`urenSheet`, `app.js:1133-1209`), de vragen op Open (`app.js:7749`); Uren-app: Te bevestigen en de tijdlijn (URN-27, URN-31).
- **Routes, functie of taak:** `GET /api/urenvoorstel?datum=` of `?van=&tot=`, met `vragen`, `geboekt` en `reizen` (`uren.mjs:958-966`); functie `urenVoorstellen` (`uren.mjs:576-621`).
- **Regels:** zonder agenda en zonder dagplan is het antwoord `gekoppeld: false` (`uren.mjs:603`, `uren.mjs:964`). Agendavoorstellen gaan door `werktijd`: geen sport, geen titel uit `NOOIT_UREN`, reisinformatie alleen als hij zeker is, zonder voorstel alleen binnen de tijd tot 18:00 (`uren.mjs:567-573`, `uren.mjs:174`). Werk zonder tijd geldt alleen voor één dag (`uren.mjs:606`, `uren.mjs:962`): per klant de eerste uitgaande mail van die dag uit de eigen mailbox in een gesprek dat niet privé is (`uren.mjs:652-666`) en elk ticket met een statuswijziging of reactie van hem op die dag (`uren.mjs:668-675`), elk 30 minuten, nooit zeker en alleen met een projectvoorstel (`uren.mjs:574`, `uren.mjs:677-678`). Het dagplan geeft per afgevinkte taak een voorstel dat nooit zeker is (`uren.mjs:628-644`). Weg vallen: wat is weggeveegd, wat de assistent schreef en daarna is gewist (`uren.mjs:610-611`) en wat al geboekt is (de titel in een notitie op die dag, `uren.mjs:612`). Met `geboekt` blijft een geboekte afspraak erin met `geboekt: true` (`uren.mjs:616`). Met `vragen` komen alleen de voorstellen die niet zeker zijn en een tijd en een voorstel hebben (`uren.mjs:965`). Elk voorstel met een project krijgt de klantnaam (`uren.mjs:618-620`).
- **Gegevens:** leest `uur`, `uur_assistent`, `project`, `klant`, `mail_messages`, `mailboxes`, `mailbox_grants`, `app_users`, `mail_weging`, de functie `learning.dagplan_af`.
- **Toets:** `toets.mjs:1198`; `urenapp/toets.mjs:191`, `urenapp/toets.mjs:196`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/urenvoorstel'`, `urenVoorstellen`, `werktijd`, `dagplanVoorstellen`, `werkZonderTijd`, `urenSheet` | `uren.mjs:958`, `uren.mjs:576`, `uren.mjs:567`, `uren.mjs:628`, `uren.mjs:647`, `app.js:1133` |

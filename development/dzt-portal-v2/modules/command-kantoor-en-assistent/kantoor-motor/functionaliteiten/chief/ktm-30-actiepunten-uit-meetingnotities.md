# KTM-30 Actiepunten uit meetingnotities

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met "maak todo's" stuurt de eigenaar de notitie van de nieuwste zakelijke afspraak van vandaag die al begon naar het model. Elk actiepunt komt als voorstel in het gesprek met Chief: een todo voor hemzelf, een ticket voor een ticketcollega, een taakmail voor een mailontvanger, of alleen een regel.
- **Stand in v1:** alleen met `kantoor.motor` aan; anders een vaste zin (`kantoor/routes.mjs:292`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** de knop Maak todo's bij Chief (module Vandaag en dag); het gesprek met Chief.
- **Routes, functie of taak:** `POST /api/kantoor {medewerker: 'chef', tekst: "maak todo's"}` (`kantoor/routes.mjs:604`); `maakTodos` (`kantoor/routes.mjs:285-323`); `todoPrompt`, `jsonUit`, `keurActiepunten`, `actiepuntVoorstel` (`kantoor/werkwoord.mjs:234-276`).
- **Regels:** `MAAK_TODOS` (`kantoor/werkwoord.mjs:218`). Zonder notitie bij een afspraak van vandaag een vaste zin (`kantoor/routes.mjs:296-300`). Staan de actiepunten van die meeting er al (open, laatste dag), dan niet nog eens (`kantoor/routes.mjs:302-304`). Het model draait op de achtergrond, zonder gereedschap, hooguit 120 s (`kantoor/routes.mjs:307`); de notitie gaat hooguit 12000 tekens mee (`kantoor/werkwoord.mjs:239`). Keuring: `wie` uit een vaste lijst, 3 tot 200 tekens, de getallentoets op de notitie, hooguit 5 (`kantoor/werkwoord.mjs:232-233`, `kantoor/werkwoord.mjs:247-256`). Elk voorstel draagt `meeting:<id>` als rij (`kantoor/werkwoord.mjs:262`). Alles in dit gesprek is privé (`kantoor/routes.mjs:288-289`, `kantoor/routes.mjs:309`). Telt niet in de daglimiet (`kantoor/routes.mjs:307`). Een fout geeft een vaste zin (`kantoor/routes.mjs:318-321`).
- **Gegevens:** leest `notitie`; schrijft `kantoor_bericht`; leest `instelling` en `gebruiker` voor het adres (`mailCollega`).
- **Toets:** `kantoor/toets-werkwoord.mjs:500`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakTodos`, `MAAK_TODOS`, `todoPrompt`, `keurActiepunten`, `actiepuntVoorstel`, `WIE_ACTIE` | `kantoor/routes.mjs:285`, `kantoor/werkwoord.mjs:218`, `kantoor/werkwoord.mjs:234`, `kantoor/werkwoord.mjs:247`, `kantoor/werkwoord.mjs:261`, `kantoor/werkwoord.mjs:232` |

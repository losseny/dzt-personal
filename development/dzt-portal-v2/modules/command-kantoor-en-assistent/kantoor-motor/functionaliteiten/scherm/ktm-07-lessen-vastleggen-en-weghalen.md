# KTM-07 Lessen vastleggen en weghalen

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vraagt de eigenaar een medewerker iets te onthouden of anders te doen, dan stelt die een les voor. Na Ja gaat de les mee in elk volgend gesprek van die medewerker of van het hele team. Een les kan weg.
- **Stand in v1:** aan; het voorstel komt alleen met `kantoor.motor` aan, want het model maakt het (KTM-36). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** `lessen` in elk paneel behalve de Board, met de knop Weg (`app.js:10537-10544`).
- **Routes, functie of taak:** actie `onthoud` (keuring `kantoor/kern.mjs:507-513`; uitvoeren `kantoor/motor.mjs:614-622`); `POST /api/kantoor {lesWeg}` (`kantoor/routes.mjs:514-520`); `GET /api/kantoor`, veld `lessen` (`kantoor/routes.mjs:460`).
- **Regels:** de actie mag alleen als het eigen bericht van de eigenaar een lesvraag is (`isLesVraag`, `kantoor/kern.mjs:639`), niet bij een opdracht van Chief en nooit bij de Board (`kantoor/motor.mjs:892-893`). Een les is 3 tot 300 tekens en mag geen getal bevatten dat niet in de feiten staat (`kantoor/kern.mjs:509-511`). Het id is vast per voorstel, medewerker en tekst: een tweede Ja geeft geen tweede les (`kantoor/motor.mjs:616-619`). In de prompt hooguit `MAX_LESSEN` = 30 lessen, nieuwste eerst gekozen (`kantoor/kern.mjs:620`, `kantoor/motor.mjs:896-897`). Weghalen zet `weg_op`; de rij blijft (`kantoor/routes.mjs:516`). Audit `kantoor.les_weg` (`kantoor/routes.mjs:518`).
- **Gegevens:** schrijft en leest `kantoor_les`.
- **Toets:** `kantoor/toets.mjs:884`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `isLesVraag`, tak `onthoud` in `keurEen`, `doeZelf` tak `onthoud`, tak `lesWeg` | `kantoor/kern.mjs:639`, `kantoor/kern.mjs:507`, `kantoor/motor.mjs:614`, `kantoor/routes.mjs:514` |

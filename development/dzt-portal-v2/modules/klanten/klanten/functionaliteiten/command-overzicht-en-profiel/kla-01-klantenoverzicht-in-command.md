# KLA-01 Klantenoverzicht in Command

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van alle klanten in de database met type, Care, integrator, het aantal eindklanten en locaties, het laatste mailcontact en (met de rechten) open offertes, offertes uit, open todo's en uren dit jaar. Zoeken op naam of integrator, sorteren op laatste contact, naam of uren, gearchiveerde klanten tonen.
- **Stand in v1:** de route is aan, zonder flag (`klanten/routes.mjs:240-273`). Het scherm `#klanten` is doorgestuurd: op het portaal gaat het meteen naar `/werk#klanten` (`app.js:8853-8854`) en vanaf `app.dztechnologies.dev` stuurt `naarHetPortaal` naar dezelfde plek (`app.js:121`, `app.js:129-142`). Alleen wie op `app.` met een eigen Google-sessie werkt, offline is of nog iets in de wachtrij heeft, blijft op het scherm (`app.js:134`, `app.js:137-138`). `[gecontroleerd]`.
- **Wie:** elk account; er is geen rechtencheck op de route zelf. Velden hangen af van de rechten in `zichtbaar` (`klanten/routes.mjs:41-44`): `offerte.lezen` (open offertes), `deal.lezen` (offertes uit), `rapport.alle` (uren dit jaar), `mail.gebruiken` (laatste mail), de eigenaar (todo's, `klanten/routes.mjs:145`). Op de host van het portaal alleen de eigenaar (`server.mjs:1550`).
- **Schermen:** Command `#klanten` (`toonKlanten`, `app.js:8852-8889`), in het menu onder Klanten en sales (`app.js:537`). Ook gelezen door Opvolgen (`app.js:8566-8568`) en voor de spraaktermen (`app.js:9983`).
- **Routes, functie of taak:** `GET /api/klanten` (`klanten/routes.mjs:240`). Het deel met `items` (afspraken per klant) staat in KLA-39.
- **Regels:** volgorde actief eerst, dan op naam (`klanten/routes.mjs:247`); locaties zijn de actieve projecten (`klanten/routes.mjs:244`); eindklanten zijn klanten met `via_klant_id` op deze klant (`klanten/routes.mjs:245`); Care is `CARE_SQL` en nooit bij een demo-klant (`klanten/routes.mjs:246`, `werk/kern.mjs:17-19`); open offertes hebben status `concept` of `verstuurd` (`klanten/routes.mjs:249`); uren tellen vanaf 1 januari van het lopende jaar (`klanten/routes.mjs:241`, `klanten/routes.mjs:250`); offertes uit zijn deals op `Proposal` of `Negotiation` (`klanten/routes.mjs:37`, `klanten/routes.mjs:269`); het laatste contact is de nieuwste mail per klant (`klanten/routes.mjs:256-257`, `klanten/routes.mjs:266`); de tier volgt KLA-12 (`klanten/routes.mjs:265`). Het antwoord zegt of de klantgegevens gelezen zijn of nog laden (`klanten/routes.mjs:259`); het scherm vraagt dan tot vijf keer opnieuw met 6000 ms ertussen (`app.js:8888`).
- **Gegevens:** leest `klant`, `project`, `offerte`, `uur`, `care_contract`, `externe_ref`, de klantgegevens van KLA-10 en de mailtabellen van KLA-11.
- **Toets:** `klanten/toets.mjs:245` (Overzicht), `klanten/toets.mjs:502` (zelfde uitkomst uit PostgreSQL).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/klanten'`, `zichtbaar` | `klanten/routes.mjs:240`, `klanten/routes.mjs:41` |
| `toonKlanten` | `app.js:8852` |

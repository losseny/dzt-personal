# URN-18 Agendasuggesties lezen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de afspraken uit de eigen gekoppelde agenda als suggestie voor uren, met een voorstel voor project en taak.
- **Stand in v1:** aan voor de route; geen flag in de code van de route (`uren.mjs:935-946`). De schermen zijn doorgestuurd: Command `#uren` opent `/urenapp` en `jedag` en `vandaag` openen `/` (`app.js:117`, `app.js:121`, `app.js:389-390`, `app.js:129-143`). `[gecontroleerd]`.
- **Wie:** de ingelogde gebruiker, alleen zijn eigen agenda.
- **Schermen:** Command `#uren` (lijst en raster, `app.js:665`, `app.js:697-705`, `app.js:794-798`); Je dag en Home met `?werktijd=1` (`app.js:1312`, `app.js:7876`).
- **Routes, functie of taak:** `GET /api/agenda?van=&tot=&werktijd=` (`uren.mjs:935-946`).
- **Regels:** de periode is hooguit 31 dagen (`uren.mjs:408`). De agenda telt alleen als het e-mailadres van de agenda dat van de gebruiker is (`uren.mjs:415`). Weg vallen: afgezegd, zonder begin- of eindtijd, de soorten `fromGmail`, `workingLocation`, `outOfOffice` en `focusTime`, door hemzelf afgewezen, een privétitel volgens `PRIVE`, een werkblok of potlood van DZT Mail (`uren.mjs:144-148`, `uren.mjs:135`); een afspraak waarvan de beschrijving zegt dat hij niet aanwezig is (`nietBij`, `uren.mjs:441-445`, `uren.mjs:416`); reistijd binnen 30 minuten voor of na sport (`uren.mjs:425-429`, `uren.mjs:434`); een duur van 0 of meer dan 1440 minuten (`uren.mjs:155`). Een suggestie krijgt `onzeker` bij een titel die met HOLD of onder voorbehoud begint, bij een als vrij getoonde afspraak of bij een eigen antwoord misschien (`uren.mjs:153`). Een suggestie krijgt `fysiek` bij een echte plaats die geen reisblok is (`uren.mjs:136-141`, `uren.mjs:154`). Met `werktijd=1` gelden ook de filters van `werktijd` (`uren.mjs:567-573`) en komt het id van de voorbereidingsnotitie mee (`uren.mjs:942-945`).
- **Gegevens:** leest de Google-agenda via de meegegeven functie `agenda`; leest `notitie`; voor het voorstel zie URN-19.
- **Toets:** `toets.mjs:933`, `toets.mjs:1263-1273`.
- **Zekerheid:** `[gecontroleerd]`; de regels `PRIVESPORT` en `isReisinfo` staan in niet gelezen bestanden.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/agenda'`, `eigenSuggesties`, `agendaSuggesties`, `nietBij`, `PRIVE`, `fysiekePlek` | `uren.mjs:935`, `uren.mjs:407`, `uren.mjs:144`, `uren.mjs:441`, `uren.mjs:135`, `uren.mjs:140` |

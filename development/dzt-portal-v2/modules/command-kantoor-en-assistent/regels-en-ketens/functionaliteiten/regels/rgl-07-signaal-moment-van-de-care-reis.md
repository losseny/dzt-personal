# RGL-07 Signaal: een moment van de Care-reis staat klaar

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een open moment van de Care-reis (welkom, Health Check, kerst, termijn en andere) wordt een signaal op Open tot het moment op klaar gaat. Ook een Care-project met een offerte op akkoord maar zonder Care-contract wordt een signaal.
- **Stand in v1:** aan; regel `care-reis`, alleen voorstel (`regels/werkstromen.json:37-43`). `[gecontroleerd]`.
- **Wie:** het systeem; het signaal is voor de eigenaar.
- **Schermen:** Open, groep Signalen; link `#klant/<klant_id>` (`regels/kern.mjs:80`).
- **Routes, functie of taak:** trigger `care_moment` (`regels/kern.mjs:76-82`); bron `leesCareMomenten` (`regels/routes.mjs:31-38`).
- **Regels:**
  - De bron leest momenten met `stand = 'open'`, met bij een Health Check de stand van het Care-rapport over dat kwartaal (`regels/routes.mjs:31-34`), plus Care-projecten met een offerte op `akkoord` zonder contract als soort `contract` (`regels/routes.mjs:36-38`).
  - Momenten van soort `onderhoud`, `onboarding` of `certificaat` met een werkitem vallen weg (`regels/kern.mjs:79`).
  - Titel uit `CARE_TITEL` plus de klantnaam; de zin komt in volgorde uit `CARE_CODE`, een concept in Command, `CARE_RAPPORT`, `CARE_ZIN` of `Staat klaar.` (`regels/kern.mjs:80-81`, `regels/kern.mjs:147-157`). Nooit een melding (`regels/kern.mjs:77`). Sleutel `care-moment:<id>`.
  - Een tekst in `CARE_ZIN` noemt een persoon voor de kerstlijst (`regels/kern.mjs:150`, namen niet overgenomen).
- **Gegevens:** leest `care_moment`, `care_contract`, `klant`, `care_rapport`, `project`, `offerte`.
- **Toets:** `care/toets.mjs:80` (de ronde met `care_moment`); `regels/toets.mjs:147` (elke trigger tegen de CHECKs van `regel_treffer`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TRIGGERS.care_moment`, `leesCareMomenten` | `regels/kern.mjs:76`, `regels/routes.mjs:31` |
| `CARE_TITEL`, `CARE_ZIN`, `CARE_CODE`, `CARE_RAPPORT` | `regels/kern.mjs:147-157` |

# KTM-15 Ja, Aanpassen of Nee op een voorstel

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke actie die een medewerker of de code voorstelt, staat leesbaar in het gesprek met Ja, Aanpassen en Nee. Pas Ja voert uit. Nee doet niets. Aanpassen verandert alleen de velden die per soort mogen. Een voorstel kan meer acties tegelijk dragen (een reeks).
- **Stand in v1:** aan. `[gecontroleerd]`
- **Wie:** de eigenaar; de actie moet aan staan voor de medewerker die hem voorstelde (`kantoor/routes.mjs:156-157`).
- **Schermen:** `voorstel` en `aanpasPaneel` in het scherm Kantoor (`app.js:10483-10512`); het Chief-gesprek op Vandaag (`app.js:6546`, `app.js:6614`); het werkitem (`app.js:8061`); het portaal (`portaal/portaal.js:2132`).
- **Routes, functie of taak:** `POST /api/kantoor {doe}`, `{doe, aangepast}`, `{nee}` (`kantoor/routes.mjs:511`); `beslis` (`kantoor/routes.mjs:130-169`); `pasAan` (`kantoor/kern.mjs:695-800`); `doeZelf` (`kantoor/motor.mjs:562-807`). De acties per soort: KTM-07, KTM-09, KTM-31 tot en met KTM-35, KTM-42; offerte, prijsaanvraag en opvolgconcept in de module Kantoor-hulp.
- **Regels:** alleen een bericht met een actie uit `VOORSTEL` van de medewerker in zijn eigen gesprek, met slot op de rij (`FOR UPDATE`), anders 404 (`kantoor/routes.mjs:35-36`, `kantoor/routes.mjs:133-134`); al ja of nee gezegd geeft 409 (`kantoor/routes.mjs:135`). Nee zet `nee` en raakt ook de stand in het offertedossier of de offerte (`kantoor/routes.mjs:136-144`). Aanpassen: alleen velden uit `VELDEN`, ids en bronnen blijven uit het opgeslagen voorstel, een mailadres nooit aan zichzelf (`kantoor/kern.mjs:688-723`). Bij een prijsaanvraag of een offerte zonder offerte-id kiest de eigenaar de klant (`kantoor/routes.mjs:152-155`). Een voorstel dat de code bij een rij van Open maakte, mag ook als het recht uit staat (`isRijVoorstel`, `kantoor/routes.mjs:42-43`). Gelukt: `gedaan` en `ja`; mislukt: de knoppen blijven (`kantoor/routes.mjs:159-162`). Een reeks slaat bij een nieuwe Ja over wat al lukte (`kantoor/motor.mjs:646-654`); hooguit 3 acties, nooit een nieuwe mail in een reeks, nooit afvinken en een nieuwe stap in dezelfde keten samen (`kantoor/kern.mjs:620`, `kantoor/kern.mjs:650`, `kantoor/kern.mjs:674-677`). De uitkomst komt als bericht onder het voorstel (`kantoor/routes.mjs:165-166`). Audit `kantoor.<soort>` en `kantoor.nee_<soort>` (`kantoor/routes.mjs:142`, `kantoor/routes.mjs:167`).
- **Gegevens:** schrijft `kantoor_bericht`, `offerte_inkoop.opvolg_code`, `offerte.calculator_code`; leest `kantoor_recht`.
- **Toets:** `kantoor/toets.mjs:322`, `kantoor/toets.mjs:338`, `kantoor/toets.mjs:931`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `beslis`, `VOORSTEL`, `RIJ_ACTIES`, `isRijVoorstel`, `pasAan`, `VELDEN`, `doeZelf`, `keurAntwoord` | `kantoor/routes.mjs:130`, `kantoor/routes.mjs:35`, `kantoor/routes.mjs:42`, `kantoor/routes.mjs:43`, `kantoor/kern.mjs:695`, `kantoor/kern.mjs:688`, `kantoor/motor.mjs:562`, `kantoor/kern.mjs:646` |

# KPO-05 Overview: de stand, wat de klant moet doen en deze week

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de beginpagina. Bovenaan de stand van de oplevering, één zin over het systeem (alle bewaakte apparaten werken, of welke een storing hebben), het blok For you to look at (offertes die op akkoord wachten, vragen van DZT, acties op naam van de klant), Your customers, tegels (open acties, storingen, open tickets, leveringen onderweg), een melding bij facturen over de vervaldatum en panelen met open acties, This week, storingen, open tickets, de nieuwste documenten en Contact.
- **Stand in v1:** aan, achter de flag `klantportaal` (`klantportaal/routes.mjs:228`).
- **Wie:** wie het portaal ziet (KPO-01).
- **Schermen:** `/mijn#overview` (`klantportaal/scherm.js:249-290`).
- **Routes, functie of taak:** geen eigen route: `GET /api/mijn`. Functies `standBlok`, `opleverBlok`, `nodigBlok`, `dezeWeek`, `overzicht` (`klantportaal/scherm.js:186`, `:201`, `:218`, `:152`, `:249`).
- **Regels:** zonder bewaakt apparaat zegt het portaal niets over online of offline, alleen dat het systeem niet bewaakt wordt (`klantportaal/scherm.js:189-191`). Bewaakt = `projectdoc.bewaakt` of een rij in `apparaat` (`klantportaal/routes.mjs:329`); storing = `storing_sinds` gezet en een melding in de laatste 24 uur (`klantportaal/routes.mjs:328`). Een offerte staat in For you to look at zolang er nog geen ticket "Quote approval" voor die versie is (`klantportaal/scherm.js:216`, `klantportaal/scherm.js:220`). This week loopt van maandag tot en met zondag in de tijd van de lezer en neemt datums van acties, zendingen, tickets en documenten (`klantportaal/scherm.js:152-168`). Een tegel of paneel zonder inhoud valt weg (`klantportaal/scherm.js:262-275`). De oplevering toont vóór het tekenen het aantal nagelopen punten en daarna wie tekende, de restpunten en het rapport (`klantportaal/scherm.js:201-213`); de gegevens komen uit `opleveringVoorKlant` (`klantportaal/routes.mjs:370`). Een factuur is te laat als er nog iets open staat na de vervaldatum, gerekend in Amsterdamse tijd (`klantportaal/scherm.js:17`, `klantportaal/scherm.js:276`).
- **Gegevens:** zie KPO-01.
- **Toets:** `klantportaal/toets.mjs:182` (storing aan ticket, contact), `klantportaal/toets.mjs:195` (bewaakt zonder melding); het scherm zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `overzicht`, `standBlok`, `nodigBlok`, `dezeWeek`, `opleverBlok` | `klantportaal/scherm.js:249`, `:186`, `:218`, `:152`, `:201` |
| `akkoordGestuurd` | `klantportaal/scherm.js:216` |

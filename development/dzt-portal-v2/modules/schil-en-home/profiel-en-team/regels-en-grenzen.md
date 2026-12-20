# Profiel en team: regels en grenzen

**Module:** [Profiel en team](profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wie erbij mag

- De eigen kring is één definitie in `hulp.mjs:13-15` (`BUITEN_KRING`, `inKring`, `KRING_SQL`). Profiel, seizoen, de eigen stand en Wie is waar gebruiken hem voor de toegang en voor de lijst van mensen (`profiel/routes.mjs:39`, `seizoen/routes.mjs:42`, `seizoen/routes.mjs:53`, `kantoorscherm/routes.mjs:95`, `wieiswaar/routes.mjs:103`).
- Wie er niet bij mag krijgt 404 met `onbekend`, niet 403 (`profiel/routes.mjs:39`, `kantoorscherm/routes.mjs:127`, `wieiswaar/routes.mjs:103`, `team/jedag.mjs:130`). Uitzondering: de beloning en de moeilijkheid geven 403 (`seizoen/routes.mjs:65`, `seizoen/routes.mjs:72`).
- Een profiel wijzigt alleen de persoon zelf: `PUT /api/profiel` heeft geen id (`profiel/routes.mjs:65-66`).
- De eigen stand zet alleen de persoon zelf: de route schrijft op `ik.id` (`kantoorscherm/routes.mjs:144-146`).
- Je dag gebruikt een eigen grens: iedereen behalve de agent (`team/jedag.mjs:130`).
- De rol `kantoorscherm` komt op elk adres alleen bij het dashboard (`server.mjs:1571-1576`).

## Privacy

- Het dashboard en het board tonen van een afspraak nooit de titel of de plek: alleen wie, de tijden en of het op locatie is, of alleen de stand met hooguit één tijd (`kantoorscherm/routes.mjs:53-54`, `kantoorscherm/aanwezig.mjs:89-90`).
- Het schermaccount krijgt geen klantnaam: de naam wordt uit de titel gehaald en het veld `klant` is leeg (`kantoorscherm/routes.mjs:32-37`, `kantoorscherm/routes.mjs:45`).
- Wie is waar toont bij een klant alleen de klantnaam, bij het buitenland alleen het land, bij een privé-afspraak alleen het tijdvak; grijs heeft geen reden (`wieiswaar/routes.mjs:63`, `wieiswaar/routes.mjs:86-87`, `wieiswaar/routes.mjs:95`).
- Een stagiair ziet op Wie is waar van een ander geen klantnaam en geen titels (`wieiswaar/routes.mjs:87`, `wieiswaar/routes.mjs:96`, `wieiswaar/routes.mjs:116`).
- De watchtower leest geen agenda en geen klanten (`team/jedag.mjs:142`, `team/jedag.mjs:153-155`).
- De seizoensmelding noemt alleen de eigen plaats en punten (`seizoen/push.mjs:20-24`).
- Van een bron wordt alleen de dag bewaard; de sleutel van een bron staat alleen als hash in de database (`wieiswaar/routes.mjs:154-156`, `wieiswaar/beheer.mjs:16`).
- De profielfoto wordt alleen aan de eigen kring gegeven (`profiel/routes.mjs:91-94`).

## Wat naar een model gaat

- Alleen de ronde `seizoen-moeilijkheid`: het id, de titel en de eerste 600 tekens van de omschrijving van open werkitems (`seizoen/routes.mjs:87-95`). De code keurt het antwoord (`seizoen/routes.mjs:96-102`).
- In de andere bestanden van de module is geen aanroep van een model gevonden; de commentaren noemen ze een regel, geen AI (`profiel/routes.mjs:7`, `kantoorscherm/routes.mjs:4`, `wieiswaar/routes.mjs:4`).

## Audit

| Audit-actie | Wanneer | Vindplaats |
|---|---|---|
| `profiel.gewijzigd` | Het eigen profiel opgeslagen; zonder inhoud | `profiel/routes.mjs:72` |
| `profiel.foto` met code `gezet` of `weg` | Foto gezet of weggehaald | `profiel/routes.mjs:84`, `profiel/routes.mjs:47` |
| `nieuws.geplaatst` | Een nieuwsbericht geplaatst | `team/jedag.mjs:219` |
| `doel.gezet` met voor wie | Een doel gezet of aangepast | `team/jedag.mjs:236` |

Geen audit in de code van: afvinken en gelezen op Je dag, `doelAf`, de eigen stand, de beloning, de moeilijkheid (wel `moeilijkheid_door`), het sein van een bron en het beheerscript (`team/jedag.mjs:200-205`, `team/jedag.mjs:239-266`, `kantoorscherm/routes.mjs:138-148`, `seizoen/routes.mjs:62-77`, `wieiswaar/routes.mjs:150-157`, `wieiswaar/beheer.mjs:13-31`).

## Bon en idempotentie

- `/api/jedag` en `/api/seizoen` staan in `ZONDER_BON`: er komt geen bon in `command_receipt` (`server.mjs:1116`). Hoe de mutatielaag verder werkt hoort bij de module `server`.
- Nieuws: dezelfde schrijver met dezelfde titel binnen twee minuten plaatst geen tweede bericht (`team/jedag.mjs:214-216`).
- Een ticket kan niet twee keer worden afgevinkt (`team/jedag.mjs:257`); `gelezen` twee keer doet niets (`team/jedag.mjs:203`).
- De seizoensmelding: de sleutel van `seizoen_push` is gebruiker en week; de rij wordt voor het versturen geschreven (`migraties/1087-seizoen-push.sql:12`, `seizoen/push.mjs:42-43`).
- Eén doel per persoon per week (`migraties/1015-nieuws-doel.sql:37`); één rij per persoon in `aanwezig_zelf` en in `wieiswaar_stand` (`migraties/1327-aanwezig-zelf.sql:6`, `migraties/1480-wie-is-waar.sql:9`).

## Wat de module niet doet

- De routes `GET /api/dashboard`, `GET /api/wieiswaar`, `GET /api/team`, `GET /api/seizoen` en `GET /api/profielen` schrijven niets.
- Er is geen geschiedenis van aanwezigheid: elke nieuwe keuze en elk sein overschrijft de ene rij (`kantoorscherm/routes.mjs:144-145`, `wieiswaar/routes.mjs:155-156`).
- De punten worden niet opgeslagen; de stand wordt bij elke vraag berekend uit de view (`seizoen/routes.mjs:28`).
- De route van het seizoen geeft alleen het lopende kwartaal (`seizoen/routes.mjs:57`).
- De module verstuurt geen mail; de enige melding naar buiten is de push van PRF-30.

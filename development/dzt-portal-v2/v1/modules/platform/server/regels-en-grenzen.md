# Server: regels en grenzen

**Module:** [server](server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat de server altijd afdwingt of nooit doet, los van één functionaliteit.

## Bereikbaarheid

- De server luistert alleen op `127.0.0.1`, poort 8096 (`server.mjs:223`, `server.mjs:1792`). Een tweede luisteraar bestaat alleen met `config.voordeur` en laat alleen de host `KLANT` door van één afzender (`server.mjs:1796-1798`).
- Een onbekende host krijgt geen identiteit (`server.mjs:436`).
- Wat op een adres of voor een rol niet in de lijst staat, krijgt 404 met `{ fout: 'onbekend' }`: het antwoord zegt niet of het pad elders bestaat (`server.mjs:1333-1348`, `server.mjs:1404`, `server.mjs:1542-1589`).

## Volgorde van de sloten bij één verzoek

1. MCP-host (`server.mjs:1294`).
2. Health, upload van de webofferte, het voorvoegsel van de assistent, openbare bestanden, de kennislink (`server.mjs:1305-1330`).
3. Het filter per host (`server.mjs:1332-1348`, `server.mjs:1404`).
4. De ingangen voor de identiteit (`server.mjs:1351-1481`).
5. De identiteit en het account (`server.mjs:1485-1510`).
6. Het tweede slot van de eigenaar (`server.mjs:1516-1540`).
7. De koppeling, de webofferte, het portaal voor de eigenaar, de rollen met een eigen lijst, de startpagina per host, de stagiair (`server.mjs:1542-1589`).
8. Stromen buiten de router, statische bestanden, DZT Mail (`server.mjs:1591-1615`).
9. De router, met CSRF en de mutatielaag (`server.mjs:1616-1645`).

## Wijzigen

- Elk wijzigend verzoek via de router is één transactie; faalt iets, dan is er niets geschreven en is er geen bon (`server.mjs:1149-1169`).
- Een POST zonder `Idempotency-Key` wordt geweigerd met 428, behalve op de paden zonder bon (`server.mjs:1140`).
- Dezelfde sleutel met een andere inhoud of van een andere gebruiker geeft 409 (`server.mjs:1160`).
- Een verzoek uit een wachtrij op een toestel voor een ander account wordt niet uitgevoerd (`x-dzt-als`, `server.mjs:1144-1145`).
- Hooguit drie mutaties tegelijk; wachten hooguit een minuut (`server.mjs:1127-1129`).
- Wijzigen alleen als JSON en zonder vreemde herkomst (`server.mjs:1173-1177`).
- Een body is hooguit 65.536 bytes, behalve op een vaste lijst van paden (`server.mjs:1621`).

## Audit

- De audit wordt geschreven op de verbinding van de transactie, dus samen met de wijziging of niet (`hulp.mjs:17-20`).
- `audit_event` kan alleen groeien (`migraties/004-audit-en-idempotentie.sql:14-18`).
- Audit-acties die `server.mjs` zelf schrijft: `gebruiker.access_gekoppeld` (`server.mjs:506`), `gebruiker.aangemaakt` (`server.mjs:757`), `gebruiker.gewijzigd` (`server.mjs:784`), `gebruiker.toegang` (`server.mjs:795`), `gebruiker.access_ontkoppeld` (`server.mjs:805`), `gebruiker.verwijderd` (`server.mjs:827`), `klant.aangemaakt` (`server.mjs:837`), `klant.gewijzigd` (`server.mjs:873`), `project.aangemaakt` (`server.mjs:884`), `project.gewijzigd` (`server.mjs:911`), `taak.aangemaakt` (`server.mjs:917`), `uur.aangemaakt` (`server.mjs:705`), `uur.gewijzigd` (`server.mjs:718`), `uur.gewist` (`server.mjs:729`).
- De koppeling staat als zichzelf in de audit, ook als hij namens de eigenaar werkt (`hulp.mjs:20`).

## Privacy en het logboek

- Bij een serverfout komt geen inhoud in het log: een lange reeks tekens met een cijfer in het pad wordt gemaskeerd en de melding gaat alleen mee waar er geen waarde in kan staan (`server.mjs:1654-1659`).
- Geen bon op paden waar het antwoord privé is of een wachtwoord bevat (`server.mjs:1112-1116`, `server.mjs:1135-1137`).
- De ingangen voor het seintje en het sein van Wie is waar lopen buiten bon en audit (`server.mjs:1424-1438`).
- De inlogpagina neemt nooit tekst uit de adresbalk over (`server.mjs:1250-1259`).

## Rechten

- Geldrechten (`geld.`, `bank.`, `factuur.`, `tarief.`) blijven alleen bij het account van de eigenaar, wat de rol ook geeft (`server.mjs:322`, `server.mjs:524`).
- Het agent-account komt nooit binnen via Google, Access of lokaal (`server.mjs:518`) en zijn rechten staan in de code, niet in `rol_permissie` (`server.mjs:377`, `server.mjs:495`).
- Een module per persoon kan alleen uit, nooit aan boven de rol (`hulp.mjs:40-59`).
- De eigenaar is één vast e-mailadres in de code (`server.mjs:316`; adres niet overgenomen).

## SQL

- Tabel- en kolomnamen die uit de catalogus komen gaan door `pgIdent` (alleen kleine letters, cijfers en `_`, optioneel met een schema) (`server.mjs:454-456`).
- In `corrigeerbaar` komt de tabelnaam in de SQL; hij is beperkt tot `rit` en `declaratie` (`hulp.mjs:75`).
- `KRING_SQL` wordt samengesteld uit de vaste lijst `BUITEN_KRING` (`hulp.mjs:15`).

## Database

- De app draait met de rol `runtime`; migraties met de rol `eigenaar` (`db.mjs:13-20`, `server.mjs:1701-1707`).
- Een statement van de app duurt hooguit twee minuten (`db.mjs:31`).
- Een toegepaste migratie mag niet meer veranderen; anders start de server niet (`db.mjs:107`).

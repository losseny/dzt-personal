# Rinkel: knelpunten

**Module:** [Rinkel](rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

1. **De afzenderadressen staan vast in de code.** `RINKEL_IPS` bevat twee adressen met de datum 3 november 2026 (`rinkel/routes.mjs:13`).
   Verandert Rinkel zijn adressen, dan weigert het portaal elke gebeurtenis; dat komt alleen als `vreemd_ip` in het log
   (`rinkel/routes.mjs:25`). Of Rinkel wijzigingen aankondigt, is `[onbekend]`.
2. **Antwoord vóór verwerking.** Rinkel krijgt altijd `200` zodra de sleutel klopt (`server.mjs:1449`). Mislukt de verwerking, dan staat
   alleen een foutcode in het log (`server.mjs:1450`) en stuurt Rinkel niet opnieuw. Ook de uitkomsten `geen_klant`, `onbekende_opnemer` en
   `onbekend_gesprek` worden nergens vastgelegd (`rinkel/routes.mjs:28`).
3. **Volgorde van twee gebeurtenissen.** Het opnemen werkt alleen als het inkomende gesprek al in `rinkel_gesprek` staat
   (`rinkel/routes.mjs:33-34`). Beide worden na het antwoord los verwerkt (`server.mjs:1449-1450`); het inkomende gesprek wacht op
   `klantData()`, bij de eerste lezing tot 7 seconden (`klanten/routes.mjs:35`, `klanten/routes.mjs:79`). Komt het opnemen eerder klaar, dan
   `onbekend_gesprek` en geen regel. Hoe vaak dat gebeurt is `[onbekend]`.
4. **Opruimen hangt aan het volgende gesprek.** Zie [verschillen](verschillen-documentatie-en-code.md); zonder inkomend gesprek blijven rijen
   staan (`rinkel/routes.mjs:42`).
5. **Herkenning hangt aan een andere module.** Zonder Notion-sleutel en met `crm.postgres` uit geeft `klantData` `null` en wordt geen enkele
   beller herkend, zonder melding (`klanten/routes.mjs:70`, `rinkel/kern.mjs:19`). Een klant zonder rij in `externe_ref` wordt nooit herkend
   (`rinkel/kern.mjs:22`, `rinkel/routes.mjs:43`). De data kan tot 10 minuten oud zijn (`klanten/routes.mjs:35`).
6. **Nederland als aanname.** Een nummer met één `0` vooraan krijgt altijd `31` (`rinkel/kern.mjs:9`). Een buitenlands nummer dat in de
   stamdata zonder landnummer staat, wordt zo een ander nummer.
7. **Eén naam bij meer contactpersonen.** Hebben meer contactpersonen van dezelfde klant hetzelfde nummer, dan wint de laatste in de lijst
   (`rinkel/kern.mjs:27`). Welke dat is, hangt af van de volgorde van de klantdata `[onbekend]`.
8. **Het team aan het e-maildomein.** Wie een regel kan krijgen, volgt uit een vast domein in de SQL van `TEAM` (`rinkel/routes.mjs:15`).
   Een collega met een ander adres of een ander adres in Rinkel dan in `gebruiker.email` krijgt niets (`rinkel/routes.mjs:35-36`).
9. **Vaste host in het script.** `PUBLIEK` staat in `scripts/rinkel.mjs:8` als kopie van `server.mjs:226`, met de opmerking dat importeren de
   hele server laadt. Twee plekken voor dezelfde waarde.
10. **Sleutelbeheer alleen op de server.** Aanmaken, intrekken en de stand gaan alleen met een script als databaserol eigenaar
    (`scripts/rinkel.mjs:1-4`, `scripts/rinkel.mjs:16`); er is geen scherm en geen audit van deze handelingen in het script.
11. **Het script staat in een andere map.** `scripts/rinkel.mjs` is in [indeling.md](../../../aanpak/indeling.md) toegewezen aan
    `uitrol-en-bewaking` (via `scripts/`), terwijl het alleen tabellen van deze module beheert.
12. **De route niet in de inventaris.** `POST /api/rinkel/<sleutel>` wordt met `startsWith` herkend (`server.mjs:1447`) en ontbreekt
    daardoor in de routelijst van de inventaris; een zoektocht op routes vindt hem niet.

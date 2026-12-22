# Onderzoek: uren op een ticket zonder project

> **Status:** onderzocht door Claude op 22 december 2026, op vraag van Losseny (*"dit weet ik nu niet zeker, zou je dit niet zelf kunnen onderzoeken??"*). Punt 1 van het voorstel is besloten (Losseny, 22 december 2026: *"akkoord"*); de rest is meegenomen in de eerste versie waarop hij dezelfde dag akkoord gaf.

**Hoort bij:** [uren.md](uren.md) en [klanten.md](klanten.md).

## Wat er nu gebeurt

| Bevinding | Bron |
|---|---|
| Een uur moet in v1 altijd op een project en een soort werk staan | `migraties/001-basis.sql`, tabel `uur` |
| Bij uren op een ticket kies je zelf een project; dat van het ticket of de klant staat bovenaan | `werk/scherm.js:1659`, `urenBlad` |
| Alle 12 open tickets van Henz staan zonder project; op SER-864 is wel 3:00 uur geschreven | portaal, klantkaart en ticket, 22 december 2026 |
| Van zes bekeken tickets had er een (SER-281) een project | portaal, SER-864, 870, 830, 346, 281 en 936 |
| Op vijf projecten staan zowel "Support with contract" als "Support without contract" | portaal, projecten 58, 12, 56, 59 en 21 |
| Andere klanten met open tickets hebben op hun projecten geen soort werk voor support, zoals HVC en Tata Steel | portaal, projecten 14, 311, 9 en 16 |
| Een Care-contract hangt in v1 aan een klant en een project en heeft inbegrepen minuten | `migraties/023-care-contracten.sql` |
| Het Care-rapport herkent support aan woorden in de naam van het soort werk | `care/rapport.mjs:162`, `CARE_TAAK` |
| SER-281 staat op klant Circet (de integrator), het project ervan op klant Louis Vuitton | portaal |

Een deel van de projecten is dus eigenlijk een locatie, waarop support wordt geschreven.

**Niet gezien:** op welk project de uren van collega's op tickets precies staan. De koppeling laat alleen het totaal per ticket zien.

## Voorstel

1. `TimeEntry` heeft altijd een klant en daarnaast een project, een ticket of allebei. Niet geen van beide.
2. `ServiceContract` (in v1 `care_contract`) hangt aan een klant en een locatie, niet aan een project.
3. Of een supportuur is inbegrepen volgt uit het contract, niet uit de naam van het soort werk.
4. `SalesRate` kan voor een project gelden of voor een klant (losse support).
5. Een ticket krijgt de eindklant als klant. De integrator volgt uit het project of de klant.

## Nog te vragen aan Dennie

Dit raakt de facturen: hoe wordt losse support zonder contract nu gefactureerd en tegen welk tarief?

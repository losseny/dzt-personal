# Entiteiten: apparatuur

> **Status:** besloten (Losseny, 22 december 2026: *"akkoord"*); voorstel van Claude

**Hoort bij:** [entiteiten.md](entiteiten.md), met de regels voor splitsen.

In v1 staan apparaten op twee plekken: `projectdoc` (de documentatie, 29 kolommen, aan een project) en `apparaat` (de monitoring, aan een klant). De tabel `projectdoc` heeft een kolom `soort` met daarin ook toegangsgegevens en documenten. Een apparaat staat in v2 een keer in de database, op een locatie van de klant.

| Entiteit | Wat erin staat | Verwijst naar | In v1 |
|---|---|---|---|
| `Device` | naam, soort, serienummer, IP, MAC, firmware, stand, bewaakt of niet | `CustomerLocation`, `DeviceModel`?, `MountingPoint`?, `Project`? (geplaatst bij) | `projectdoc`, `apparaat` |
| `DeviceModel` | merk, model en foto, een keer voor alle klanten | | `projectdoc.merk`, `model`, `projectdoc_modelfoto` |
| `DeviceCredential` | login en versleuteld wachtwoord | `Device` | `projectdoc.login`, `wachtwoord` |
| `DeviceSoftware` | product en versie | `Device` | `projectdoc_software` |
| `DeviceReplacement` | oud en nieuw apparaat, datum en reden | `Device`, `Ticket`? | `projectdoc_vervanging` |
| `DeviceAlert` | een melding uit de monitoring | `Device`, `Ticket`? | `apparaat_melding` |
| `RemoteAccess` | hoe je op een locatie inlogt op afstand | `CustomerLocation` | `projectdoc`, soort `toegang` |
| `RemoteSession` | wie wanneer verbonden was | `RemoteAccess`, `User` | `toegang_verbinding` |
| `MountingPoint` | een plek voor een apparaat: nummer, naam, status, volgende stap | `CustomerLocation`, `Project`? | `projectdoc_punt` |
| `Cable` | nummer, type, lengte, van waar naar waar | `CustomerLocation`, `Device`? (twee keer) | `projectdoc_kabel` |
| `Drawing` | een tekening van een locatie | `CustomerLocation` | `projectdoc_tekening` |
| `NetworkDiscovery` | een apparaat dat Neryx zag en dat nog beoordeeld moet worden | `CustomerLocation`, `Device`? | `neryx_waarneming` |
| `License` | licentiecode, product, aantal en Care Plus van en tot | `Customer`, `CustomerLocation`?, `Project`? | `licentie` |

- De stippen op een tekening (`DrawingPin`) zijn een koppeltabel zonder eigen module.
- `Device` en `DeviceAlert` stonden eerst bij Tickets en verhuizen naar deze groep.
- Een wachtwoord staat apart van het apparaat, zodat wie apparaten mag zien niet vanzelf wachtwoorden ziet.

## Nog te bepalen

- V1 bewaart de vorige waarden van een plek of apparaat (`projectdoc_versie`). De audit van v2 bewaart alleen welke velden zijn gewijzigd. Of de oude waarden erbij moeten is nog open.

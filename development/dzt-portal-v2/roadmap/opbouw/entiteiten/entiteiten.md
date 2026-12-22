# Opbouw: de entiteiten van v2

> **Status:** besloten als eerste versie (Losseny, 22 december 2026: *"oke akkoord"*); opgesteld door Claude. Wat onder "Open vragen" staat is nog open.

**Hoort bij:** [../opbouw.md](../opbouw.md) en [../database.md](../database.md).

**Waarom dit bestand bestaat:** een module hangt in v2 aan een entiteit. Hoe de entiteiten zijn verdeeld bepaalt dus of services en controllers kort blijven.

## Wat Losseny heeft gezegd (22 december 2026)

| Onderwerp | Woorden van Losseny |
|---|---|
| Module en entiteit | *"er komt niet zomaar een service module alleen entitieten krijgen modules"*; mail, wachtrijen en externe API's komen in `infrastructure` |
| Volle service | Als een service te vol wordt *"betekent voor een groot deel dat we niet goed hebben nagedacht over de database schema"* |
| Module in een module | *"de parent child modules weet ik nog niet zeker of ik die wil houden. die laten we open voor nu"* |
| Volgende stap bij een ticket | *"eerdere stappen ook kunnen zien"*: dus een eigen entiteit `FollowUp` |
| Locatie van een klant | *"ja"* op de vraag of er klanten met meerdere locaties zijn, waarbij je per locatie de projecten, tickets en apparaten wilt zien: dus een eigen entiteit `CustomerLocation` |
| Meer locaties | *"klanten kunnen meerdere locaties hebben"*: het gaat om de klant, niet om één project over meer locaties |
| Locatie van een project | *"akkoord"* op het voorstel van Claude dat een project altijd één locatie heeft; een taak krijgt geen eigen locatie, die volgt uit het project |
| Wachten in twee entiteiten | *"akkoord"* op het voorstel van Claude om `TicketWait` en `ProjectTaskWait` apart te houden |
| Wachten | *"ja"* op de vraag of je achteraf wilt terugzien hoe lang en waarop een taak of ticket heeft gewacht: dus eigen entiteiten `TicketWait` en `ProjectTaskWait` |
| Waar een uur bij hoort | *"akkoord"*: een uur heeft altijd een klant, met daarbij een project of een ticket. Onderzoek: [uren-zonder-project.md](uren-zonder-project.md) |
| Dev-items | *"akkoord"*: een dev-item wordt een gewone projecttaak, met de status Review erbij; geen eigen entiteit `DevItem` |
| Indeling | *"B is goed"*: een map en een databaseschema per groep; daarna *"met keuze b wil ik nu ook geen paren child module meer"*: alle modules staan naast elkaar binnen hun groep |
| Rollen | *"meerdere rollen"* per persoon, zonder losse uitzonderingen per persoon: zie [gebruikers.md](gebruikers.md) |
| Bestanden | *"ik denk remote-docuemnt"* in plaats van `Attachment`, in de template en het portaal; en *"nee de aws hoeft alleen local voor nu"*. Zie [bestanden.md](bestanden.md) |
| Waar het schema staat | *"de schema die we hebben gedaan wil ik voor nu alleen uitgebreid in dzt personal vast gelegd hebben"*: dus nog geen tabellen in code |
| Wie uren maakt | *"ja uren worden gemaakt door een employee toch??"*: uren, week, timer en kosttarief horen bij een `Employee`, niet bij een `User`. Na de vraag of `User` beter is: *"oke is goed"* op het advies om `Employee` te houden |

## Wanneer een tabel wordt gesplitst

1. Er is een kolom `soort` en de code doet per soort iets anders.
2. Een groep kolommen hoort bij elkaar en is voor veel rijen leeg.
3. Een deel heeft een eigen begin, einde of status.
4. Er kunnen er meer van zijn, of de geschiedenis moet te zien zijn.

Wordt een service toch te vol, dan in deze volgorde: de tabel splitsen, verplaatsen naar `infrastructure`, pas daarna een tweede service in dezelfde module.

Een tabel die alleen twee dingen koppelt (zoals ticket en label) krijgt geen eigen module.

## De groepen

| Groep | Bestand |
|---|---|
| Gebruikers | [gebruikers.md](gebruikers.md) |
| Klanten | [klanten.md](klanten.md) |
| Projecten | [projecten.md](projecten.md) |
| Uren | [uren.md](uren.md) |
| Tickets | [tickets.md](tickets.md) |
| Facturen | [facturen.md](facturen.md) |
| Meldingen en instellingen | [meldingen-en-instellingen.md](meldingen-en-instellingen.md) |
| Reizen en kosten | [reizen-en-kosten.md](reizen-en-kosten.md) |
| Personeel | [personeel.md](personeel.md) |
| Apparatuur | [apparatuur.md](apparatuur.md) |
| Documenten en oplevering | [oplevering.md](oplevering.md) |
| Sales | [sales.md](sales.md) |
| Producten | [producten.md](producten.md) |
| Inkoop | [inkoop.md](inkoop.md) |
| Geld | [geld.md](geld.md) |
| Mail | [mail.md](mail.md) |
| Chat en contact | [chat.md](chat.md) |
| Notities en kennis | [notities.md](notities.md) |
| Assistent en regels | [assistent.md](assistent.md) |
| Team en beveiliging | [team.md](team.md) |
| Leren | [leren.md](leren.md) |
| Marketing | [marketing.md](marketing.md) |
| Prive en strategie | [prive-en-strategie.md](prive-en-strategie.md) |

Alle entiteiten met hun verwijzingen en een diagram per groep: [overzicht.md](overzicht.md). De afspraken voor de tabellen: [databaseschema.md](databaseschema.md).

## Entiteiten die meer groepen delen

| Entiteit | Wat erin staat | In v1 |
|---|---|---|
| `RemoteDocument` | een opgeslagen bestand: naam, type, grootte; zie [bestanden.md](bestanden.md) | `werkbijlage`, `opmerking_foto` |
| `Handover` | werk dat van de ene collega naar anderen gaat, vanaf een dag | `werk_overdracht` met `_keuze` en `_regel` |
| `UpdateRequest` | een vraag aan een collega hoe het met een ticket of taak staat, met het antwoord | `werk_updatevraag` |

## Wat uit de tabellen verdwijnt

De kolommen van Harvest, Linear en Notion (`harvest_id`, `linear_*`, `notion_*`) komen niet terug op de entiteiten: die koppelingen vervallen ([../../afbakening/afbakening.md](../../afbakening/afbakening.md), vraag 3). De oude nummers blijven vindbaar in één tabel `ExternalReference`: welk systeem, welk oud nummer, welk record in v2.

## Open vragen

| # | Vraag | Voorstel |
|---|---|---|
| 1 | ~~Wordt een locatie van een klant een eigen entiteit, los van een project?~~ | Besloten op 22 december 2026: ja. Voorstel: een project verwijst naar één locatie. Zie [klanten.md](klanten.md) |
| 2 | ~~Moet je terugzien hoe lang en waarop een ticket of taak heeft gewacht?~~ | Besloten op 22 december 2026: ja |
| 3 | ~~Een databaseschema per groep of per module?~~ | Besloten op 22 december 2026: per groep |
| 4 | ~~Een module in een module, of alles naast elkaar?~~ | Besloten op 22 december 2026: naast elkaar, in een map per groep |

## Bron

De kolommen zijn gelezen uit de migraties van v1 op commit `32aa05d1`: `CREATE TABLE` met daarna elke `ADD COLUMN`. De betekenis komt uit het commentaar in die migraties en uit `v1/modules/`. De gegevens zelf zijn niet bekeken, dus hoe vaak een kolom gevuld is, is `[onbekend]`.

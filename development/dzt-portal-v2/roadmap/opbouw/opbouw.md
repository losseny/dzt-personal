# Roadmap: techniek en opbouw

> **Status:** de techniek is besloten (NestJS, Angular, PostgreSQL); de voorkant, de database, de regels voor de template en de koppeling zijn besloten; de achterkant wordt omgewerkt naar NestJS zodra de template van Losseny er is
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [../roadmap.md](../roadmap.md). Dit is stap 5 van het plan van aanpak.

**Waarom dit bestand bestaat:** de code templates worden gemaakt uit wat hier wordt besloten ([../uitgangspunten.md](../uitgangspunten.md),
besluiten 4 en 7). Claude werkte het voorstel uit op de manier die Losseny voor stap 3 koos: zelf doen, bij twijfel vragen en daarna
doornemen.

**Waar het op steunt:** de code van de drie projecten in `~/Projects/inspirations` (gelezen op 21 december 2026), de eisen, de
besluiten over de overgang en de drie portalen en de knelpunten van v1.

## Wat er in deze map staat

| Onderwerp | Bestand | Twijfelgevallen |
|---|---|---|
| Wat Losseny al in deze techniek bouwde | [wat-losseny-al-bouwde.md](wat-losseny-al-bouwde.md) | |
| De achterkant | [achterkant.md](achterkant.md) | 4 |
| De voorkant | [voorkant.md](voorkant.md) | 3 |
| De database | [database.md](database.md) | 2 |
| De entiteiten: klanten, projecten, uren en tickets | [entiteiten/entiteiten.md](entiteiten/entiteiten.md) | |
| De regels die in de code template moeten | [regels-voor-de-template.md](regels-voor-de-template.md) | |
| De code template voor de achterkant (NestJS): eerste versie, voorstel | [template-nestjs.md](template-nestjs.md) | |
| Groepen in de algemene template | [groepen-in-de-template.md](groepen-in-de-template.md) | |
| Datum en tijd met Luxon | [datum-en-tijd.md](datum-en-tijd.md) | |
| De indeling van de map `auth` | [indeling-van-auth.md](indeling-van-auth.md) | |
| De tests: indeling en containers | [tests.md](tests.md) | |
| De documentatie in de repository van v2 | [documentatie-in-de-repo.md](documentatie-in-de-repo.md) | |
| De regels voor agents en het bijhouden van de documentatie | [regels-voor-agents.md](regels-voor-agents.md) | |
| Logging | [logging.md](logging.md) | |
| Jobs die door veel rijen lopen | [door-veel-rijen-lopen.md](door-veel-rijen-lopen.md) | |
| De koppeling voor agents en Neryx | [koppeling-agents-en-neryx.md](koppeling-agents-en-neryx.md) | 2 |

## De techniek

**Besloten op 21 december 2026: NestJS met Angular en PostgreSQL** ([../techniekkeuze.md](../techniekkeuze.md), Het besluit). ~~Voorstel
van Claude: C# met Angular en PostgreSQL.~~ Welke versies: de versies met lange ondersteuning op het moment van beginnen; niet
nagezocht. Het Angular-voorbeeld van Losseny gebruikt Angular 18.

## Het voorstel in het kort

- **Achterkant:** één toepassing in lagen, met per module een eigen deel en een toets die de grens tussen modules bewaakt. Het
  voorstel in [achterkant.md](achterkant.md) is nog voor C# geschreven en wordt omgewerkt naar NestJS.
- **Voorkant:** één Angular-project met drie toepassingen (algemeen, Mijn DZT, ontwikkeling) en gedeelde bibliotheken, met de
  bouwstenen in de vijf lagen van `pitaqueen-frontend-v4`.
- **Database:** PostgreSQL met een schema per domein en per wijziging een migratie met een weg terug.
- **Tien regels** uit de knelpunten van v1 die de template afdwingt.
- **Eén API** voor de schermen, de agents en Neryx, met dezelfde rechten.
- **Uitgesteld en open te houden in de template:** de inlogdienst ([../inloggen.md](../inloggen.md)) en waar v2 draait
  ([../uitgangspunten.md](../uitgangspunten.md), besluit 2).

## De vragen aan Losseny

Op 21 december 2026 zei Losseny *"akkoord"* op de vragen 5 tot en met 12: daar geldt wat Claude zou doen. De vragen 1, 2 en 4 waren al
besloten of vervallen; vraag 3 wordt opnieuw gesteld voor NestJS.

| # | Vraag | Wat Claude zou doen | Bestand |
|---|---|---|---|
| 1 | Wordt het C# met Angular en PostgreSQL? | Besloten: NestJS met Angular en PostgreSQL | [../techniekkeuze.md](../techniekkeuze.md) |
| 2 | ~~Services met repositories of commands met MediatR?~~ | Vervallen: een vraag over C# | [achterkant.md](achterkant.md) |
| 3 | De richting van de lagen: kent de laag met de regels de database niet? | Opnieuw te stellen voor NestJS | [achterkant.md](achterkant.md) |
| 4 | ~~AutoMapper houden?~~ | Vervallen: een vraag over C# | [achterkant.md](achterkant.md) |
| 5 | Eén toepassing met een deel per module, of grote domeinen apart? | Besloten: beginnen met één | [achterkant.md](achterkant.md) |
| 6 | Angular Material met Tailwind, of de huisstijl van DZT als basis? | De huisstijl als basis, Material voor de werking | [voorkant.md](voorkant.md) |
| 7 | Offline in de template? | Nee, later per module | [voorkant.md](voorkant.md) |
| 8 | De losse schermen bij welke toepassing? | Kantoorscherm bij algemeen; pagina's zonder inlog bij Mijn DZT | [voorkant.md](voorkant.md) |
| 9 | Dezelfde PostgreSQL-server als v1? | Een eigen database op dezelfde server | [database.md](database.md) |
| 10 | Hoe leest v2 tijdelijk uit v1? | Via een eigen laag, alleen lezen | [database.md](database.md) |
| 11 | De tools voor een agent al in de template? | De plek wel, de inhoud later | [koppeling-agents-en-neryx.md](koppeling-agents-en-neryx.md) |
| 12 | De vorm van de meldingen van Neryx na het ontleden van Neryx? | Ja | [koppeling-agents-en-neryx.md](koppeling-agents-en-neryx.md) |

## Wat hier niet in staat

- **De template voor Neryx:** Neryx is Python met React; de template volgt na het ontleden van Neryx en de keuze van de techniek daar.
- **De template voor NestJS:** die voegt Losseny later toe; hij is de basis voor de achterkant. Nieuwe vragen voor NestJS (onder meer
  welke bibliotheek voor de database) volgen als de template er is.
- **Kosten en versies** van de onderdelen zijn niet nagezocht.

## Logboek

- **21 december 2026** (Losseny: *"merge maar en dan gaan we verder"*; Claude schreef): eerste versie, na het lezen van de code in
  `~/Projects/inspirations`.
- **21 december 2026** (besluit Losseny; Claude schreef): de techniek besloten; de vragen 2 en 4 vervallen en de achterkant wordt omgewerkt naar NestJS.
- **21 december 2026** (besluit Losseny: *"akkoord"*; Claude schreef): de vragen 5 tot en met 12 besloten.

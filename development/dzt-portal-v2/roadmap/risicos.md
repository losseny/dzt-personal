# Roadmap: de risico's

> **Status:** voorstel (Claude, 21 december 2026); nog door te nemen met Losseny
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [roadmap.md](roadmap.md). Dit is stap 7 van het plan van aanpak, samen met [open-punten.md](open-punten.md).

**Waarom dit bestand bestaat:** het plan van aanpak moet zeggen wat er mis kan gaan en wie erover beslist, zodat het geen verrassing is
als het gebeurt. Claude zette de risico's op een rij uit wat in de roadmap en de ontleding staat; bij elk risico staat de bron. Er staan
geen kansen of doorlooptijden bij: die zijn niet bekend.

## De risico's

| # | Risico | Waar het uit blijkt | Wat al is besloten dat helpt | Wat nog nodig is | Wie beslist |
|---|---|---|---|---|---|
| 1 | **V1 blijft veranderen, het doel schuift mee.** Alles wat in v1 bij komt hoort bij "alles wat v1 kan" | Na het meetpunt van 20 december 2026 kwamen er binnen een paar uur tien commits bij; de supportmail is sindsdien nieuw gebouwd ([overgang.md](overgang.md)) | Bijhouden wat v1 verandert; per feature nagaan ([overgang.md](overgang.md), besluiten 2 en 3) | De regel in de `CLAUDE.md` van v1 is niet voorgelegd aan Dennie; of een module in v1 bevriest is niet afgesproken | Losseny, met Dennie |
| 2 | **Lang bouwen zonder gebruikers.** Er gaat pas iets over als de meeste kernmodules in v2 zitten | De milestones 1 tot en met 6 gaan vooraf aan de overname in milestone 7 ([milestones/milestones.md](milestones/milestones.md)) | De kern is afgebakend op vijftien modules | Hoe klein de eerste overname kan zijn | Losseny |
| 3 | **De omvang tegenover wie het bouwt.** 1946 functionaliteiten in 353 features, voor Jona (junior) en Losseny met AI, terwijl Neryx bij Losseny voorgaat | [afbakening/afbakening.md](afbakening/afbakening.md); [uitgangspunten.md](uitgangspunten.md), besluit 6 | Features per stuk op te pakken; een template met vaste regels | Een planning in de tijd ontbreekt; die geeft Claude niet | Losseny |
| 4 | **Waar v2 draait en hoe je inlogt is niet besloten.** Het raakt het fundament en de overname | On-prem is voorlopig; de inlogdienst is uitgesteld ([uitgangspunten.md](uitgangspunten.md), besluit 2; [inloggen.md](inloggen.md)) | De template houdt beide open | Het voorstel over on-prem voor Dennie (5 januari 2027) en daarna het besluit | Losseny, met Dennie |
| 5 | **De features steunen op een ontleding die niet helemaal is nagelezen.** | De tweede lezer liep 156 van de 13.826 beweringen na: 141 klopten, 15 deels ([../v1/controle/tweede-lezer/tweede-lezer.md](../v1/controle/tweede-lezer/tweede-lezer.md)). De toetsen zijn alleen op de koppen gelezen. De schrijvers van de features lazen geen code | Per feature nagaan wat v1 doet en wat er veranderd is | Bij het oppakken van een feature de functionaliteiten in de code nalopen | Losseny en Jona |
| 6 | **Regels over geld in een taal die minder afdwingt.** Facturen is een kernmodule | Het besluit voor NestJS ([techniekkeuze.md](techniekkeuze.md), Het besluit) | Geld in hele centen en tijd in hele minuten als regel voor de template ([opbouw/regels-voor-de-template.md](opbouw/regels-voor-de-template.md)) | De template moet het afdwingen; die is er nog niet | Losseny |
| 7 | **Gegevens verhuizen uit 349 tabellen.** Veel regels staan in de code en niet in de database; v1 herkent dingen op tekst | Thema "Herkennen op tekst, naam of plek" (59 knelpunten); [opbouw/database.md](opbouw/database.md) | Per module één keer overzetten, te herhalen en na te tellen | De stap bestaat nog niet; wat niet past is niet bekend voor het is geprobeerd | Losseny |
| 8 | **Wat voor één persoon is gebouwd moet met rollen worden afgeschermd.** Ook privé-onderdelen gaan mee | De herziening van de afbakening; thema "De eigenaar en één persoon als uitgangspunt" (22 knelpunten) | De eigenaar wordt een rol; rechten op één plek | Welke rollen er komen en wie welke krijgt | Losseny, met Dennie |
| 9 | **De kennis van v1 zit bij Dennie en zijn AI.** Hij is weg tot en met 4 januari 2027 | V1 is door Dennie met AI gebouwd; vragen over de bedoeling staan per module in `open-vragen.md` van de ontleding | De ontleding legt vast wat de code doet | Een moment om de open vragen per module met Dennie door te nemen | Losseny |
| 10 | **Diensten waar v1 aan hangt verdwijnen tijdens het werk.** Linear en Notion worden opgezegd; Cloudflare vervalt mogelijk | De mails van Dennie van 19 december 2026 ([uitgangspunten.md](uitgangspunten.md), On-prem; [overgang.md](overgang.md)) | De koppelingen met Notion en Linear gaan niet mee; de gegevens wel | Nagaan wat er in v1 verandert als die diensten weg zijn | Losseny |
| 11 | **AI mag niet overal.** Bij Neryx beperkt de WBSO het gebruik van AI; bij het portaal schrijft AI mee met een junior | [uitgangspunten.md](uitgangspunten.md), besluit 6 en open vraag 6 | | Welke delen van Neryx zonder AI moeten; wie het werk van AI naloopt | Losseny |
| 12 | **De assistent is nieuw werk bovenop v1.** Drie niveaus op Hermes Agent, zelf te hosten | [assistent.md](assistent.md), advies punt 6 | Eerst de koppeling met rechten per rol; de agent is daarna te vervangen | Wat een agent zelf mag doen en waarvoor een Ja nodig is | Losseny |

## Wat hier niet in staat

- **Kansen, kosten en doorlooptijden:** niet bekend en niet geschat.
- **Risico's van Neryx:** die volgen bij het plan van aanpak voor Neryx.

## Logboek

- **21 december 2026** (Claude schreef, op de werkwijze van stap 3): eerste versie.

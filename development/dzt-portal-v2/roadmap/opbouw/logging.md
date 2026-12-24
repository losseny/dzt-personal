# Opbouw: logging

> **Status:** gebouwd; staat in `main` van `~/Projects/dzt-portal-v2` (commit `83c08d5`) en van `~/Projects/templates/nestjs-api` (commit `1fdf5ac`), samengevoegd op 24 december 2026 na akkoord van Losseny: *"doe maar"*
> **Bijgewerkt tot:** 24 december 2026

**Stand:** elk verzoek komt in het log, met een nummer dat ook in het antwoord bij een fout staat. Open: waar de logs te bekijken zijn en hoe
lang ze blijven.

**Waarom dit bestand bestaat:** Losseny, 24 december 2026: *"ik wil logging gaan bespreken nu"*.

## Besloten door Losseny (24 december 2026)

| Onderwerp | Besluit |
|---|---|
| Een tekst bij elke regel | *"ik wil ook de of een message bij de loghebben"*. Claude las dit als: elke regel krijgt een leesbare tekst en bij een fout de tekst van die fout. Daarop: *"akkoord"* |
| De negen punten hieronder | *"akkoord"* op het voorstel van Claude |
| Welke verzoeken | *"elk verzoek loggen"*, op de vraag of elk verzoek met het id van de gebruiker in het log komt of dat id alleen bij fouten en geweigerde verzoeken |

Bij die vraag hoorden vier afspraken (voorstel Claude): alleen het id en geen naam of e-mailadres; een korte, vaste bewaartermijn; alleen wie
het systeem beheert kan bij het log; het log dient om fouten en beveiligingsproblemen op te lossen en niet om te kijken wat iemand op een dag deed.

**Na het bouwen**, op de vraag wat het antwoord is als een verzoek fout gaat: *"ik wil ook status in de error response hebben"*. Staat in `main`
van `~/Projects/dzt-portal-v2` (commit `d201eb8`) en van `~/Projects/templates/nestjs-api` (commit `c2a6e2a`), samengevoegd op 24 december 2026
na akkoord van Losseny: *"merge maar"*. Het antwoord is `{ status, code, message, details, requestId }`. Ook in de template: keuze van Claude.

## De negen punten (voorstel Claude, akkoord Losseny, 24 december 2026)

1. Per verzoek: route, status, duur en id van de gebruiker. Geen IP-adres, invoer of zoektekst. De health-route niet.
2. Een nummer per verzoek, op elke logregel en in het antwoord bij een fout. Een taak gebruikt zijn eigen nummer.
3. Vaste niveaus: `error` moeten wij oplossen, `warn` is opvallend (zoals een 403), `log` is normaal.
4. JSON in productie en leesbare tekst lokaal, naar de standaarduitvoer. De service beheert geen logbestanden.
5. Geen scherm of regel leest het log.
6. De logger van NestJS, niet `nestjs-pino`.
7. Een test die controleert dat een e-mailadres uit een databasefout niet in het log komt.
8. Ook in de template, zonder het deel over taken.
9. Elke regel heeft een leesbare tekst (`message`), zonder persoonsgegevens.

## Keuzes van Claude tijdens het bouwen (24 december 2026)

- Het nummer heeft 12 tekens, zodat iemand het kan voorlezen. Het zit in het antwoord bij een fout, als `requestId`.
- Van een fout van NestJS zelf komt alleen de standaardtekst van de status in het log. Bij kapotte JSON herhaalt de fouttekst een stuk van de
  invoer. `[gecontroleerd]`
- Bij een adres dat niet bestaat staat het pad in het log, zonder zoektekst.
- Een health-controle die mislukt komt wel in het log; `OPTIONS` van een browser niet.
- De tijdelijke stand bij het starten: JSON in productie, niveau `log`, tot de instellingen zijn gecontroleerd.

## Gevonden door Claude (24 december 2026)

- `dzt-portal-v2` op `ae81743` logt alleen het starten, onverwachte fouten, mislukte taken en problemen met een wachtrij. Bij een fout staat niet welk
  verzoek het was. `[gecontroleerd]`
- De `core-service` van Losseny logt elk verzoek, ook met e-mailadres, IP-adres en het hele adres (`logging.interceptor.ts`). `[gecontroleerd]`
- V1 bewaart het serverlog 14 dagen ([UIT-03](../../v1/modules/platform/uitrol-en-bewaking/functionaliteiten/starten/uit-03-het-serverlog-per-dag.md)).
  Een scherm leest gegevens uit de tekst van het log
  ([knelpunt 5](../../v1/modules/command-kantoor-en-assistent/werknemers-en-locatie/knelpunten.md)).
- Proef met de logger van NestJS 12.6.3: JSON en een eigen veld per regel werken. Een databasefout die als geheel wordt gelogd zet bij een dubbele
  waarde het e-mailadres in het log (veld `detail`). Met de optie `redact` niet, maar die maskeert geen gewone tekst. `[gecontroleerd]`
- Of `nestjs-pino` met NestJS 12 werkt: `[onbekend]`.

## Een logger per klasse

Gevraagd door Losseny, 24 december 2026: *"betkent de setuo die we hebben dat we elke keer een nieuwe logger initialisen??"* en *"is er dan geen
betere manier"*. Claude las die laatste vraag als een vraag over de logger. Uitkomst: het blijft zoals het is.

- `new Logger(Naam.name)` staat één keer per klasse en onthoudt alleen de naam. Het schrijven doet één gedeelde `AppLogger`.
  `[gecontroleerd]` in de code van NestJS 12.6.3.
- `AppLogger` wordt bij het starten twee keer gemaakt: eerst een tijdelijke en daarna die met de instellingen.
- Meegeven via de constructor geeft ook één logger per klasse, met meer code. Eén logger voor alles laat niet meer zien uit welke klasse een
  regel komt.
- `JobProcessor` heeft al een logger, dus een nieuwe job krijgt hem vanzelf.

## Nog te bepalen

- Waar de logs te bekijken zijn en hoe lang ze blijven. Dat hangt af van waar v2 gaat draaien ([../open-punten.md](../open-punten.md)).
- Een melding als een verzoek fout gaat. Gevraagd door Losseny, 24 december 2026: *"ik wil kijken als er iets mis gaat dat het dan ergens gemeld
  wordt"*, en daarna: *"naja kunnen we later naar kijken"*. Voorstel Claude, niet besloten: alleen bij status 500 en hoger, één melding per
  soort fout, in een lijst met een mail bij een nieuwe fout. ~~Voorstel Claude: bij de
  [wachter](../milestones/m01-fundament/uitrol-en-bewaking/wachter.md)~~ (24 december 2026, Claude: vervangen, want de wachter kijkt of het
  portaal bereikbaar is en niet naar losse verzoeken).

## Logboek

- **24 december 2026** (Losseny vroeg; Claude zocht uit en schreef): waarom er een logger per klasse is.
- **24 december 2026** (Losseny vroeg; Claude bouwde en schreef): `status` in het antwoord bij een fout; meldingen zijn voor later.
- **24 december 2026** (akkoord Losseny; Claude bouwde en schreef): de negen punten in het portaal en de template.
- **24 december 2026** (Losseny besloot over de verzoeken; Claude zocht uit en schreef): eerste versie.

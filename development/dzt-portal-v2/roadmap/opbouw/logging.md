# Opbouw: logging

> **Status:** in bespreking; één punt besloten, er is niets gebouwd
> **Bijgewerkt tot:** 24 december 2026

**Stand:** elk verzoek komt in het log. De andere punten zijn een voorstel van Claude en wachten op Losseny.

**Waarom dit bestand bestaat:** Losseny, 24 december 2026: *"ik wil logging gaan bespreken nu"*.

## Besloten door Losseny (24 december 2026)

| Onderwerp | Besluit |
|---|---|
| Welke verzoeken | *"elk verzoek loggen"*, op de vraag of elk verzoek met het id van de gebruiker in het log komt of dat id alleen bij fouten en geweigerde verzoeken |

Bij die vraag hoorden vier afspraken (voorstel Claude): alleen het id en geen naam of e-mailadres; een korte, vaste bewaartermijn; alleen wie
het systeem beheert kan bij het log; het log dient om fouten en beveiligingsproblemen op te lossen en niet om te kijken wat iemand op een dag deed.

## Voorstel van Claude, nog niet besloten

1. Per verzoek: route, status, duur en id van de gebruiker. Geen IP-adres, invoer of zoektekst. De health-route niet.
2. Een nummer per verzoek, op elke logregel en in het antwoord bij een fout. Een taak gebruikt zijn eigen nummer.
3. Vaste niveaus: `error` moeten wij oplossen, `warn` is opvallend (zoals een 403), `log` is normaal.
4. JSON in productie en leesbare tekst lokaal, naar de standaarduitvoer. De service beheert geen logbestanden.
5. Geen scherm of regel leest het log.
6. De logger van NestJS, niet `nestjs-pino`.
7. De punten 1 tot en met 4 ook in de template.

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

## Nog te bepalen

- Waar de logs te bekijken zijn en hoe lang ze blijven. Dat hangt af van waar v2 gaat draaien ([../open-punten.md](../open-punten.md)).
- Meldingen bij fouten. Voorstel Claude: bij de [wachter](../milestones/m01-fundament/uitrol-en-bewaking/wachter.md).

## Logboek

- **24 december 2026** (Losseny besloot over de verzoeken; Claude zocht uit en schreef): eerste versie.

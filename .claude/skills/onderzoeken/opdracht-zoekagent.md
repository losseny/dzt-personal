# Opdracht voor een zoekagent

Hoort bij de skill [onderzoeken](SKILL.md), stap 3 en 4. Gebaseerd op de opdrachten van 17 december 2026 bij het onderzoek naar de kluis.

**Welke agent:** `web-fetch` voor het lezen van pagina's. Eén agent per product of per groep bronnen, agents voor losse producten tegelijk. Zoek eerst zelf de
juiste pagina's met `WebSearch` en geef de volledige links mee. Voor een vervolgvraag over dezelfde pagina's: `SendMessage` naar dezelfde agent.

## Eerste ronde: de punten uitzoeken

```
Onderzoek <product> met ALLEEN officiële pagina's van de leverancier (<domeinen>).
Begin bij: <volledige links>.
Beantwoord elke vraag met een kort letterlijk citaat en de exacte link.
Schrijf "niet gevonden" in plaats van te gokken. Geen conclusie of advies.

1. <punt 1, als vraag die met ja, nee of een getal te beantwoorden is>
2. <punt 2>
...
Bij elk punt: welk abonnement is nodig, welke beperking geldt er, wat wordt er NIET ondersteund?
Prijs: bedrag, munt, per maand of per jaar, minimum aantal gebruikers, betaalde extra's.
```

Geef elke agent dezelfde genummerde punten, zodat de antwoorden naast elkaar passen.

## Tweede ronde: een zware bewering nalezen

Voor elke bewering waar de keuze op rust, vooral als die van een forum of uit een zoekresultaat komt.

```
Lees deze pagina's en geef per pagina: de datum van het bericht, of de schrijver bij de leverancier werkt
en de letterlijke zinnen. Schrijf "niet gevonden" als het er niet staat. Leid niets af.
A. <link>: <wat er volgens ons staat, als open vraag>
B. <link>: <...>
```

## Derde ronde: veiligheid en betrouwbaarheid

Laat de agent zoeken in de beveiligingsmeldingen van de leverancier, nvd.nist.gov, de statuspagina en onafhankelijk onderzoek. Vraag per melding: datum, ernst, wat een
aanvaller kon, of het is misbruikt en wanneer het was hersteld. Vraag dit voor **alle** opties en niet alleen voor de nieuwe.

## Wat je met het antwoord doet

- Het rapport van een agent is geen bron. Neem het citaat en de link over en noem de zekerheid.
- Open zelf de pagina als een antwoord vreemd is of als twee agents elkaar tegenspreken.
- Lukt een pagina niet (bedragen laden niet, toegang geweigerd), zeg dat en vul niets in.

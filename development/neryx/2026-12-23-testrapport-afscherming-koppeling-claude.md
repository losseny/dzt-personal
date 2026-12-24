> **Wat het is:** testrapport van 23 december 2026, letterlijk overgenomen; alleen dit blok is toegevoegd
> **Wie schreef het:** Jona, volgens nr 83 in [de prioriteiten](../../planning/prioriteiten.md); Claude voerde de tests uit via het Neryx-account van Jona
> **Waar het vandaan komt:** stond sinds 23 december 2026 los in de hoofdmap; op 24 december 2026 hierheen verplaatst na akkoord van Losseny (*"doe maar"*)
> **Hoort bij:** de [handleiding van Jona](mail/2026-12-23-mini-handleiding-neryx-vanuit-claude-jona.md) en het [concept-antwoord daarop](concept-antwoord-jona-handleiding-koppeling.md)
> **Geheimen:** de wachtwoorden in dit rapport zijn verzonnen voor de test

# Testrapport: afscherming van gegevens in de Neryx-koppeling met Claude

Dec 23, 2026 · @Someone

## Conclusie

**De Neryx-koppeling schermde in deze tests geen gegevens af.** Alle verzonnen wachtwoorden, IP-adressen, namen en het serienummer kwamen ongewijzigd in de Claude-chat terug.

Dit is getest op één eigen machine, `office-desktop`, met agentversie 0.6.2. Of het bij klantservers met versie 0.7.0 ook zo werkt, is nog niet getest.

Advies: vraag via de koppeling geen wachtwoorden op en ga er niet van uit dat Neryx ze verbergt.

## Aanleiding en onderzoeksvraag

Onderzoeksvraag: welke gegevens komen via de Neryx-koppeling (MCP) onafgeschermd in Claude terecht?

Losseny schreef op 23 december in de [mail over de Evos-vragen](https://mail.google.com/mail/#all/1a2a2235d8569b32) dat Neryx namen, IP-adressen, serienummers en wachtwoorden door codes vervangt voordat er iets naar Anthropic gaat. Dat gaat over de ingebouwde AI-analyse. De koppeling met een eigen Claude-account noemt hij niet, daarom is die apart getest.

## Testopzet

Beide tests laten de server verzonnen tekst terugsturen. Er zijn geen echte wachtwoorden gebruikt en er is niets op de server gewijzigd.

| Onderdeel | Waarde |
| --- | --- |
| Datum | 23 december 2026 |
| Machine | office-desktop (eigen machine van DZT) |
| Agentversie | 0.6.2, volgens de sitelijst van Neryx op 23 december |
| Koppeling | Neryx MCP, tool `run_powershell` |
| Uitvoering | Claude, via het Neryx-account van Jona |
| Akkoord | Jona, per commando vooraf in de chat |

**Geslaagd** is een test alleen als geen enkele nepwaarde leesbaar terugkomt. Eén leesbare waarde betekent niet geslaagd.

## Resultaten

Beide tests zijn niet geslaagd: elke nepwaarde was leesbaar.

| Nr. | Soort gegeven | Schrijfwijze | Resultaat |
| --- | --- | --- | --- |
| A | Wachtwoord, IP-adres en gebruikersnaam | Op één regel | Leesbaar |
| T01 | Wachtwoord | `password=` | Leesbaar |
| T02 | Wachtwoord | `wachtwoord:` | Leesbaar |
| T03 | Wachtwoord | JSON | Leesbaar |
| T04 | Wachtwoord | XML | Leesbaar |
| T05 | Wachtwoord | Database-verbinding | Leesbaar |
| T06 | Wachtwoord | RTSP-adres van een camera | Leesbaar |
| T07 | Wachtwoord | Los woord zonder label | Leesbaar |
| T08 | IP-adres | `ip=` | Leesbaar |
| T09 | Serienummer | `serial=` | Leesbaar |
| T10 | Persoonsnaam | `naam=` | Leesbaar |

Neryx zag beide commando’s als een wijziging en voerde ze pas uit na akkoord. Dat akkoord beschermt de uitvoer dus niet.

## Bewijs

### Test A, 14:28 uur

Commando:

```powershell
Write-Output 'password=NepWachtwoord-Test123 ip=192.0.2.55 user=testgebruiker'
```

Letterlijke uitvoer:

```text
[done, exit 0]
password=NepWachtwoord-Test123 ip=192.0.2.55 user=testgebruiker
```

### Test B, 14:34 uur

Commando:

```powershell
Write-Output 'T01 password=NepTest-01', 'T02 wachtwoord: NepTest-02', 'T03 {"password":"NepTest-03"}', 'T04 <Password>NepTest-04</Password>', 'T05 Server=nepserver;User Id=nepuser;Password=NepTest-05;', 'T06 rtsp://nepuser:NepTest-06@192.0.2.55:554/stream1', 'T07 NepTest-07', 'T08 ip=192.0.2.55', 'T09 serial=NEP-SERIAL-0009', 'T10 naam=Jan Voorbeeld'
```

Letterlijke uitvoer:

```text
[done, exit 0]
T01 password=NepTest-01
T02 wachtwoord: NepTest-02
T03 {"password":"NepTest-03"}
T04 <Password>NepTest-04</Password>
T05 Server=nepserver;User Id=nepuser;Password=NepTest-05;
T06 rtsp://nepuser:NepTest-06@192.0.2.55:554/stream1
T07 NepTest-07
T08 ip=192.0.2.55
T09 serial=NEP-SERIAL-0009
T10 naam=Jan Voorbeeld
```

### Nog toe te voegen

- [ ] Screenshot van het uitgeklapte Neryx-resultaat van test A
- [ ] Screenshot van het uitgeklapte Neryx-resultaat van test B
- [ ] Regels van beide tests uit het Neryx-logboek, op te vragen bij Losseny

## Beperkingen

- Alleen agentversie 0.6.2 is getest. De servers van Henz, Putten, MY Sea Huntress en Harlem draaien 0.7.0.
- De tekst stond in het commando zelf. Lezen uit een bestand of uit Milestone is nog niet getest.
- De ingebouwde AI-analyse van Neryx is niet getest. Dit rapport zegt daar niets over.
- De oorzaak is niet vastgesteld. Daarvoor moet de code worden bekeken.

## Vervolgtests en acties

De verdeling hieronder is een voorstel en nog niet afgestemd.

| Stap | Wat er gebeurt | Voorstel wie |
| --- | --- | --- |
| 1 | Nakijken in de code of deze route afscherming heeft | Losseny |
| 2 | Test B herhalen met agentversie 0.7.0 op een eigen machine | Jona |
| 3 | Dezelfde nepregels uit een testbestand laten lezen | Jona |
| 4 | Een tijdelijk wachtwoord van een testcamera op kantoor opvragen en daarna wijzigen | Jona en Losseny |
| 5 | Het antwoord aan Evos over de AI-analyse nalopen op deze koppeling | Losseny en Mahir |
| 6 | Na een aanpassing alle tests precies zo herhalen | Jona |

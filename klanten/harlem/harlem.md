# Klant Harlem (Superyacht Tech Hub): ticket met fouten in Milestone

**Stand:** 3 december 2026 · **Bron:** B28 (verslag van het teamoverleg,
[../../intern/overleg/2026-12-03-verslag-teamoverleg.md](../../intern/overleg/2026-12-03-verslag-teamoverleg.md)), B02 (dzt-docs
`f25b58c`, `src/content/docs/klanten/harlem-building.md`), B06 (overdrachtsgesprek). · **Opgesteld door:** Claude, op
verzoek van Losseny (3 december 2026).

**Waarom dit bestand bestaat:** in het teamoverleg kwam een ticket van deze klant ter sprake, met een voorstel hoe het op
te pakken. Het systeemdossier staat in dzt-docs (eigenaar Jona); hier staat alleen het punt uit het overleg.

**Naam:** B28 schrijft "Super Yacht Hub Haarlem". *Waarschijnlijk* is de klant bedoeld met het dossier
`klanten/harlem-building.md` in dzt-docs (Superyacht Tech Hub, contact Nigel) en "Harlem" in
[../overdrachtsgesprek-amine.md](/Users/losseny/Projects/roadmap/internal/overdrachtsgesprek-amine.md). Niet bevestigd.

**WBSO:** troubleshooting is beheer; telt niet (Regeling art. 2 onder s). *Inschatting* Claude, 3 december 2026.

## 1. Wat er gezegd is

*Bron:* B28, onderdeel "Ticket Super Yacht Hub Haarlem". Wie het zei: [onbekend].

**Problemen in het ticket:**
- de BITS-service;
- "security exception communication errors" in de Milestone-logs;
- "recording state flaps" op meerdere camera's, in een burst van zes tegelijk.

**Voorstel** (in het overleg; wie: [onbekend]): misschien kan Jacob ernaar kijken. Eerst met AI een uitgebreid
troubleshoot-document maken, "niet te voorgekauwd", als test voor hem.

## 2. Wat Claude ernaast vond (3 december 2026)

| Wat | Bron |
|---|---|
| Het Mobile Server-certificaat (`video.superyachttechhub.com`, Let's Encrypt) is geldig tot 20 januari 2027 en wordt met de hand vernieuwd (geen geplande taak in win-acme) | dzt-docs `klanten/harlem-building.md`, frontmatter en "Let's Encrypt, 90 dagen" |
| In het dossier staan nog open punten: poort van de Mobile Server, XProtect-versie, servers en toegang | dzt-docs `klanten/harlem-building.md`, "Nog invullen (Amine)" |

*Of* de "security exception communication errors" met certificaten te maken hebben: [onbekend]; niet nagegaan. Het is
een mogelijke richting voor het troubleshoot-document. *Voorstel* Claude, 3 december 2026, niet besloten.

## 3. Acties

| Id | Actie | Wanneer | Eigenaar | Stand |
|---|---|---|---|---|
| HA-01 | Troubleshoot-document maken (met AI) voor de drie problemen, als oefening voor Jacob | [onbekend] | [onbekend]; Jacob als uitvoerder voorgesteld (B28) | open |

## Logboek

- **3 december 2026** (Losseny leverde B28 aan; Claude verwerkte): eerste versie.

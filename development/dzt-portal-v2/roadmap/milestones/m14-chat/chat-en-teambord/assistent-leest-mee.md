# Feature: De assistent leest mee in gekozen gesprekken

> **Status:** gepland
> **Milestone:** [Milestone 14: Chat en teambord](../m14-chat.md)
> **Module in v1:** [Chat en teambord](../../../../v1/modules/mail-en-communicatie/chat-en-teambord/chat-en-teambord.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md); [eisen](../../../eisen.md), eis 7 en eis 10; [de assistent](../../../assistent.md)

## Wat de gebruiker kan

De leden van een groep maken die groep koppelbaar, of halen dat weg. De assistent leest daarna de berichten van een koppelbare groep.

## Vervangt uit v1

- CHT-15 - Een groep koppelbaar maken voor Claude
- CHT-16 - Claude leest koppelbare groepen

## Stand in v1

Achter de flag `chat.koppeling` (false); alleen de eigenaar leest, lokaal via de MCP.

## Wat anders moet dan in v1

- Eis 10: de admin-agent leest mee, de team-agent alleen in gekozen gesprekken, de klant-agent niet.
- Eis 7: de koppeling voor agents heeft rechten per rol.
- knelpunt 17: Namen en adressen in de code
- knelpunt 18: De leesregel voor Claude staat in een omschrijving
- knelpunt 19: Elk lid kan een ander overrulen

## Hangt af van

Gesprekken met collega's en groepen (deze module); de koppeling voor agents met rechten per rol; het privacyfilter.

## Open vragen

Wat een agent zelf mag doen en waarvoor eerst een Ja nodig is, wordt later bepaald ([de assistent](../../../assistent.md)).

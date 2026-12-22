# Roadmap: de chat

> **Status:** wens van Losseny; nog niet besproken of uitgewerkt
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [roadmap.md](roadmap.md).

**Waarom dit bestand bestaat:** Losseny, 21 december 2026: *"De chat functies moeten ook beter. Exht discord level chat. Dus hier
moeten we goed over nadenken"*.

## Wat de chat in v1 kan

Uit de ontleding, module [chat-en-teambord](../v1/modules/mail-en-communicatie/chat-en-teambord/chat-en-teambord.md) (27
functionaliteiten samen met het teambord):

- Berichten in een gesprek met één collega of in een groep met een naam.
- Reacties, draadjes, "is aan het typen", gelezen, @naam en een melding in de inbox.
- Alleen wie in een gesprek zit, leest het.
- Achter vlaggen: je scherm delen in een gesprek met één collega; een groep koppelbaar maken zodat de eigenaar haar via Claude leest
  (CHT-16).
- De chat staat in de Werk-schil (`/werk#chat`, op `service.`, `projecten.` en het portaal).

De knelpunten van de chat staan in [knelpunten-v1/mail-en-communicatie.md](knelpunten-v1/mail-en-communicatie.md), onder
chat-en-teambord.

## Wat "Discord-niveau" kan betekenen

Losseny, 21 december 2026: *"Alles wat te maken heeft berichten. Mischien niet per se de kanalen. Maar hier kunnen later dieper op
gaan"*. Het gaat dus om alles rond berichten; kanalen zijn niet per se nodig. De uitwerking volgt later.

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Wat bedoel je met Discord-niveau: welke dingen uit Discord mis je in de chat van v1 (bijvoorbeeld kanalen per onderwerp, spraak of video, bestanden delen, zoeken, rollen per kanaal)? | Losseny | Alles wat met berichten te maken heeft; kanalen niet per se; later dieper (21 december 2026) |
| 2 | Wie chat er: alleen het team, of ook de klant of een partner? | Losseny | Voor nu alleen het team; misschien later ook de klant (21 december 2026: *"voor nu alleen team mmisschien later ook de klant"*) |
| 3 | Hoe hangt de chat samen met de assistent die meeleest ([assistent.md](assistent.md))? | Losseny | De admin-agent leest mee; de team-agent alleen in gekozen gesprekken (zie assistent.md, 21 december 2026) |

## Logboek

- **21 december 2026** (Losseny noemde de wens; Claude schreef): eerste versie met wat de chat in v1 kan.
- **21 december 2026** (Losseny antwoordde; Claude schreef): wat Discord-niveau betekent en wie chat.
- **22 december 2026** (Losseny besloot; Claude schreef): geen bellen en geen scherm delen in v2: *"we gaan geen call of screenshare functionaliteiten in bouwen"*. De indeling in entiteiten is voor nu goed; de chat wordt later in detail besproken. Zie [opbouw/entiteiten/chat.md](opbouw/entiteiten/chat.md).

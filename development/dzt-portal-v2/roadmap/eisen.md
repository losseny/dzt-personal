# Roadmap: eisen voor v2

> **Status:** besloten (Losseny, 21 december 2026: *"dit is goed"*); de formulering is van Claude, elke eis komt uit wat Losseny zei of besloot
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [roadmap.md](roadmap.md).

**Waarom dit bestand bestaat:** gevraagd door Losseny, 21 december 2026: *"maak een korte lijst eisen voor v2"*.

**Hoe te lezen:** de kolom Soort zegt hoe vast een eis is. **Besluit** is besloten door Losseny. **Gezegd** is wat Losseny zei, nog
niet als besluit. **Voorkeur** is een voorkeur van Losseny. De kolom laat zien waar een eis vandaan komt. Op 21 december 2026 keurde
Losseny de hele lijst goed (*"dit is goed"*); sindsdien geldt elke eis als besloten.

## De eisen

| # | Eis | Soort | Bron |
|---|---|---|---|
| 1 | V2 kan alles wat v1 kan: de 1976 functionaliteiten uit de ontleding. | Gezegd | [doel.md](doel.md) §2; [../v1/index/index.md](../v1/index/index.md) |
| 2 | V2 is beter dan v1 in alle gevallen: minder fouten, een duidelijke structuur en code die goed te onderhouden is. | Gezegd | [doel.md](doel.md) §1; de 997 knelpunten van v1 in [knelpunten-v1/themas.md](knelpunten-v1/themas.md) |
| 3 | ~~V2 kan later naar de cloud. Het moment en de aanbieder zijn nog niet bepaald.~~ Vervangen op 21 december 2026: V2 draait voorlopig on-prem, zoals Dennie wil; het echte besluit volgt na het onderzoek van Losseny. | Besluit (21 december 2026), voorlopig | [uitgangspunten.md](uitgangspunten.md), besluit 2; eerder: [doel.md](doel.md) §1 |
| 4 | V2 is er voor drie soorten gebruikers: het team, de klant via Mijn DZT en Neryx. | Gezegd | [doel.md](doel.md) §3 |
| 5 | Meldingen, storingen en andere berichten van Neryx komen in v2 binnen, zodat het team ziet dat een camera of systeem niet werkt. Hoe dat nu precies gaat, moet nog worden uitgezocht. | Gezegd | [doel.md](doel.md), "Meldingen van Neryx als tickets" |
| 6 | Neryx krijgt toegang met een sleutel per box. | Voorkeur | [doel.md](doel.md), "Toegang van Neryx" |
| 7 | V2 heeft een koppeling voor agents met rechten per rol, die ook de grens tussen admin, team en klant bewaakt. | Besluit (21 december 2026) | [assistent.md](assistent.md), Besluiten |
| 8 | V2 krijgt een assistent op Hermes Agent, met drie niveaus: admin (Dennie en Losseny, ziet alles), team (minder) en klant (minder). Drie losse agents of één met drie rollen: later. | Gezegd | [assistent.md](assistent.md), "Opzet: drie agents" |
| 9 | De admin-agent volgt het Kantoor met Chief op. | Besluit (21 december 2026) | [assistent.md](assistent.md), Besluiten |
| 10 | Meelezen in de chat: de admin-agent wel, de team-agent alleen in gekozen gesprekken, de klant-agent niet. | Gezegd | [assistent.md](assistent.md), "Opzet: drie agents" |
| 11 | De chat van v2 kan alles rond berichten op het niveau van Discord; kanalen zijn niet per se nodig. Voor nu alleen voor het team, misschien later ook voor de klant. | Gezegd | [chat.md](chat.md) |
| 12 | V2 kan later uitbreiden met nieuwe functies (*"De meer komt later wel bij"*). | Gezegd | [doel.md](doel.md) §2 |

## Nog geen eis

- **De techniek:** besloten op 21 december 2026: NestJS met Angular en PostgreSQL ([techniekkeuze.md](techniekkeuze.md)). Staat niet als eis in de lijst; het is een keuze voor de uitvoering.
- **Wat een agent zelf mag doen** en waarvoor eerst een Ja nodig is: later te bepalen ([assistent.md](assistent.md)).
- **Hoe de chat er precies uitziet:** later dieper uitwerken ([chat.md](chat.md)).

## Logboek

- **21 december 2026** (Losseny vroeg; Claude schreef): eerste versie, uit doel.md, assistent.md en chat.md.
- **21 december 2026** (besluit Losseny: *"dit is goed"*): de lijst goedgekeurd.
- **21 december 2026** (besluit Losseny: *"oke zijn doel is on prem. Dan doen we dat voorlopig en maken we echt een besluit na mijn onderzoek."*; Claude schreef): eis 3 vervangen. De oude tekst is doorgestreept blijven staan.

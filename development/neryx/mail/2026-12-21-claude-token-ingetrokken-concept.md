# Concept: Neryx, AI-analyse en vragen werken niet (Claude-token van Amine ingetrokken)

- **Wat het is:** mail van Losseny aan Dennie over de ingetrokken Claude-token van Neryx en wat er nodig is om het op te
  lossen ([onderzoek](../2026-12-21-claude-token-ingetrokken.md)).
- **Aan:** Dennie (dennie@dztechnologies.nl); **cc:** Jona (jona@dztechnologies.nl) en Mahir (mahir@dztechnologies.nl).
  Keuze van Claude: Dennie beslist over het account (README van neryx, regel 95); Mahir stelde de vraag in SER-864; Jona
  liep er op 8 december 2026 tegenaan.
- **Reageert op:** geen thread; nieuwe mail.
- **Gevraagd door Losseny** (21 december 2026): *"maak een mail"*.
- **Geschreven met** de skill `schrijf-mail`. **Opgesteld door:** Claude, 21 december 2026.
- **Stand:** versie 1, niet in Gmail, niet verstuurd.

---

**Onderwerp:** Neryx: AI-analyse en vragen werken niet sinds 3 december

Hoi Dennie,

De AI-analyse in Neryx werkt sinds 3 december niet meer, en vragen stellen via Neryx ook niet. Mahir liep er vandaag
tegenaan bij Henz, Jona al op 8 december. De meldingen en de metingen van de agents werken wel gewoon.

De oorzaak is de Claude-login die Neryx gebruikt. Die hing aan het Max-abonnement van Amine en is ingetrokken. Ik heb het
nagekeken in de database van Neryx: de laatste geslaagde analyse was op 3 december om 10:44, daarna mislukt elke run,
zo'n 125 per dag. Een test op de server gaf dezelfde fout: "OAuth token revoked".

Voor de oplossing is een login van een Claude-account van DZT nodig. Daarmee maak ik een nieuwe token, zet ik die op de
server en in de kluis en herstart ik Neryx. Daarna test ik het opnieuw.

Kan ik daarvoor ons Claude Team-account gebruiken, of wil je er een apart account voor? Zolang dat niet geregeld is, komen
er geen bevindingen van First Mate AI en kunnen we via Neryx niets opvragen.

Groet,
Losseny

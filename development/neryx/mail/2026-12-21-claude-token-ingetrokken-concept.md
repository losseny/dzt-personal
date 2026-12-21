# Concept: Neryx, AI-analyse en vragen werken niet (Claude-token van Amine ingetrokken)

- **Wat het is:** mail van Losseny aan Dennie over de ingetrokken Claude-token van Neryx en wat er nodig is om het op te
  lossen ([onderzoek](../2026-12-21-claude-token-ingetrokken.md)).
- **Aan:** Mahir (mahir@dztechnologies.nl) en Jona (jona@dztechnologies.nl); **cc:** Dennie (dennie@dztechnologies.nl).
- **Reageert op:** geen thread; nieuwe mail.
- **Gevraagd door Losseny** (21 december 2026): *"maak een mail"*.
- **Geschreven met** de skill `schrijf-mail`. **Opgesteld door:** Claude, 21 december 2026.
- **Verstuurd** door Claude op verzoek van Losseny (*"ja verstuur en als comment op de ticket"*), 21 december 2026, versie 2, als nieuwe mail (bericht en thread `1a2997ddcd9252a2`, aan Mahir en Jona, cc Dennie).
- **Opmerkingen van Losseny:**
  - versie 1 (21 december 2026): *"naar mahir en jona met dennie in cc en dan vragen of ze de accunt credentials weten van
    support@ want daar heeft dennie amine zijn mail naar veradnert en gelijk de claude account"*. Verwerkt in versie 2:
    andere ontvangers; de vraag over het Team-account eruit; de vraag naar de inloggegevens van support@ erin.
- **Feit van Losseny** (21 december 2026, niet nagekeken): Dennie heeft de mail van Amine naar support@ omgeleid.

---

**Onderwerp:** Neryx: AI-analyse en vragen werken niet sinds 3 december

Hallo Mahir en Jona,

De AI-analyse in Neryx werkt sinds 3 december niet meer, en vragen stellen via Neryx ook niet. Mahir, daarom kon je vandaag
bij Henz niets opvragen; Jona liep er op 8 december ook al tegenaan. De meldingen en de metingen van de agents werken wel
gewoon.

De oorzaak is de Claude-login die Neryx gebruikt. Die hing aan het Max-abonnement van Amine en is ingetrokken. Ik heb het
nagekeken in de database van Neryx: de laatste geslaagde analyse was op 3 december om 10:44, daarna mislukt elke run,
zo'n 125 per dag. Een test op de server gaf dezelfde fout: "OAuth token revoked".

Dennie heeft de mail van Amine naar support@ omgeleid. Weten jullie de inloggegevens van support@, of waar die staan? Dan
kan ik via die mail proberen in te loggen op het Claude-account van Amine en een nieuwe token aanmaken. Die zet ik op de
server en in de kluis, daarna herstart ik Neryx en test ik het opnieuw.

Groet,
Losseny

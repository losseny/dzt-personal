# Punten voor een aparte mail over de kluis (wachtwoorden en geheimen)

- **Wat het is:** de punten over wachtwoorden en geheimen die uit het concept-antwoord aan Dennie over de klantdocumentatie
  zijn gehaald, voor een aparte mail over de kluis. Nog geen concept.
- **Herkomst:** besluit Losseny, 12 december 2026: *"ik denk dat de wachtwoorden en secrest gedeelte beter in de mail over
  kluis moet en dat we hier kort zeggen dat het een probleem is en dat ik dit in een ander mail bespreek"*. Achtergrond en
  bronnen: [onderzoek-bitwarden-en-passbolt.md](onderzoek-bitwarden-en-passbolt.md) §3e tot en met §3i.
- **Aan wie:** [onbekend]; voor de hand ligt Dennie, met Jona (zijn voorstel van 4 december 2026). Niet besloten.
- **Opgesteld door:** Claude, 12 december 2026.

## Punten

1. **Probleem:** wachtwoorden staan op drie plekken: 1Password (teamdocument `kantoor/dzt-voor-het-team.md:29`), de kluis
   van het portaal en "later Bitwarden" (kennisartikel klantdocumentatie).
2. **Voorkeur Losseny:** één kluis, Bitwarden: interne wachtwoorden, wachtwoorden die via het portaal tijdelijk gedeeld
   worden met klanten of installateurs, later de geheimen van Neryx (Secrets Manager).
3. **Vraag aan Dennie:** is het zo bedoeld dat een partner in Documentatie wachtwoorden kan laten tonen
   (`werk/projectdoc.mjs:241`, `server.mjs:319`)? Wens Losseny: alleen in overleg en per klus.
4. **Vraag aan Dennie:** eist een klant (bijvoorbeeld in een tender) dat de gegevens bij DZT blijven? Dat bepaalt: cloud EU
   van Bitwarden, zelf hosten bij een provider zoals Hetzner, of zoals Neryx (op kantoor, beheer via Headscale). Alleen via
   VPN (voorstel Jona) werkt voor het team, niet voor installateurs.
5. **Vraag:** tijdelijk tonen via het portaal met een Send-link (Bitwarden-server op internet) of via Secrets Manager
   (alleen het portaal op internet).
6. **Reactie aan Jona** op zijn voorstel (toegezegd door Losseny op 5 december 2026), met de eisen: per klus, delen met
   externen, audit, vorige waarden; prijzen en certificaten (§3g).

## Logboek

- **12 december 2026** (besluit Losseny; Claude schreef): eerste versie, met de punten uit het concept aan Dennie.
- **12 december 2026** (Claude): verwerkt in [concept-mail-kluis.md](concept-mail-kluis.md), versie 6, als concept in Gmail gezet.
- **12 december 2026** (Claude): de mail over de kluis is verstuurd (bericht `1a26ac0f8ad872ff`).

# De kluis: 1Password tegenover Bitwarden, langs de punten van Dennie

**Stand:** 17 december 2026: uitgezocht, nog te bespreken per punt. Geen besluit. Nog niets geantwoord aan Dennie.

**Waarom dit bestand bestaat:** Dennie kwam op 16 december 2026 terug op Bitwarden EU ([mail](mail/2026-12-16-1password-voorkeur-dennie-en-rapport-jona.md)).
Losseny, 17 december 2026: *"nee laten we dit eerst even onderzoeken en bespreken per pnt"*.

**Opgesteld door:** Claude, 17 december 2026, uit de documentatie en forums van 1Password en Bitwarden en het
[rapport van Jona](bijlagen/2026-12-16-onderzoek-wachtwoordbeheer-dzt-v2.0-jona.pdf) (versie 2.0). **Niets is getest.**

| # | Punt | 1Password Business | Bitwarden Enterprise | Klopt het punt van Dennie? |
|---|---|---|---|---|
| 1 | Offline wijzigen | Ja, in de app (medewerker 1Password op het forum, 2021). Later gesynchroniseerd. In een actueel helpartikel niet gevonden | Nee, offline alleen lezen (help) | Ja; testen |
| 2 | Zelfde wachtwoord voor engineer en portaal | Ja: een service account leest dezelfde kluis, alleen lezen, per kluis | Niet met Secrets Manager (aparte plek, koppeling met de gewone kluis niet gevonden). Wel met de CLI, maar dan staat het masterwachtwoord op de server | Ja |
| 3 | Kosten per jaar, excl. btw (rapport Jona) | 5 gebruikers 479,40 euro; 10 gebruikers 958,80 euro | met 2 plekken Secrets Manager: 5 gebruikers 648 dollar; 10 gebruikers 1.008 dollar | Ja |
| 4 | Installateur alleen tijdens de klus | Gast: een kluis tegelijk, 20 gasten inbegrepen, einddatum niet gevonden | Einddatum op een collectie niet gevonden | Moet bij beide via het portaal |
| 5 | Wie heeft wat opgevraagd | Gebruiksrapport: tonen, kopieren, invullen en ophalen door een service account; tot 12 maanden. Alleen bekijken niet altijd (rapport Jona, forum) | Eventlog: bekeken en gekopieerd, onbeperkt bewaard; niet als de app geen verbinding heeft | Kan bij beide, niet sluitend |
| 6 | Versleutelde lokale back-up, aantoonbaar terug te zetten | **Niet ingebouwd.** Export (1PUX) is onversleuteld en met de hand. Medewerker 1Password, 23 februari 2026: geen versleutelde export en geen automatische back-up; 29 oktober 2026: geen plannen bekend | Ja: export met wachtwoord, ook met een script | **Hier zit de beperking van 1Password** |

## Verder gevonden

- **Service accounts:** toegang en rechten zijn na het maken niet te wijzigen; een kluis erbij betekent een nieuw service account. Maximaal 100.
  Een service account per schip of locatie past daarbij (voorstel Claude). Intrekken werkt meteen.
- **Conflict offline:** wijzigen twee mensen hetzelfde item, dan blijven beide waarden in het item staan en moet iemand de juiste kiezen (forum, juni 2025).
- **Regio:** een bestaand account verhuist niet naar de EU; nieuw account op 1password.eu en items kopieren. Bestanden gaan niet mee.
- **Offline en logs:** hoe 1Password gebruik zonder internet vastlegt: niet gevonden.

## Bespreking per punt

Nog te doen; per punt het standpunt van Losseny.

- [ ] 1. Offline wijzigen
- [ ] 2. Zelfde wachtwoord voor engineer en portaal
- [ ] 3. Kosten
- [ ] 4. Installateur alleen tijdens de klus
- [ ] 5. Logs
- [ ] 6. Back-up

## Bronnen

- 1Password: support.1password.com/export, /guests-teams, /reports, /regions; www.1password.dev/service-accounts (get-started, manage-service-accounts,
  rate-limits); 1password.com/pricing/business
- Forum 1Password: "Will I be able to make changes in 1PW 8 when not online?" (oktober 2021), "How do you access 1Password vaults if there is no internet access?"
  (december 2021), "How 1Password resolve edit conflict" (juni 2025), "Automate backup / export" (februari en oktober 2026)
- Bitwarden: bitwarden.com/help/using-bitwarden-offline, /secrets-manager-overview, /cli, /event-logs, /export-shared-vaults, /encrypted-export; /pricing/business

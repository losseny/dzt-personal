# Bron: instellingen van het Entry-paneel SHERPA vóór de update (11 december 2026, rond 15:35)

- **Wat het is:** zeven foto's van het scherm van de oude NUC (Net2 Entry Configuration Utility 2.18.7513), met de
  instellingen van het Entry-paneel in gebruik, vóór de firmware-update. Stap B0 van §2r.
- **Gemaakt door:** Losseny, 11 december 2026, rond 15:35 (foto's van het scherm, via WhatsApp naar de Mac); aangeleverd in de
  sessie met Claude. Overgenomen door Claude: de waarden hieronder zijn afgelezen van de foto's.
- **Inloggen:** site "Default", met de engineer code die op het paneel werkte (zes cijfers). De code van vier cijfers uit het
  bericht van de CTO van 9 december 2026 werd geweigerd. Codes: `[geheim weggelaten]`; in de kluis.
- **Er is niets gewijzigd** (gezegd door Losseny: alleen gekeken; niet nagekeken door Claude).
- **Waarom het hier staat:** de utility kan niets exporteren (trainer, 10 december 2026) en een factory reset zet een paneel
  terug naar fabrieksinstellingen (Paxton, 12:06). Deze foto's zijn de terugval.

## Foto's

| # | Scherm | Bestand |
|---|---|---|
| 1 | Overzicht panelen | [1-overzicht-panelen.jpeg](2026-12-11-entry-instellingen-voor/1-overzicht-panelen.jpeg) |
| 2 | Information | [2-information.jpeg](2026-12-11-entry-instellingen-voor/2-information.jpeg) |
| 3 | Network | [3-network.jpeg](2026-12-11-entry-instellingen-voor/3-network.jpeg) |
| 4 | Video | [4-video.jpeg](2026-12-11-entry-instellingen-voor/4-video.jpeg) |
| 5 | Sound | [5-sound.jpeg](2026-12-11-entry-instellingen-voor/5-sound.jpeg) |
| 6 | Operation | [6-operation.jpeg](2026-12-11-entry-instellingen-voor/6-operation.jpeg) |
| 7 | SIP | [7-sip.jpeg](2026-12-11-entry-instellingen-voor/7-sip.jpeg) |
| 8 | Site Settings: Security (gemaakt rond 15:46 in de utility 2.19, vóór de update) | [8-site-security.jpeg](2026-12-11-entry-instellingen-voor/8-site-security.jpeg) |
| 9 | Site Settings: SIP Account (Basic) | [9-site-sip-account.jpeg](2026-12-11-entry-instellingen-voor/9-site-sip-account.jpeg) |
| 10 | Site Settings: SIP Address Book | [10-site-sip-address-book.jpeg](2026-12-11-entry-instellingen-voor/10-site-sip-address-book.jpeg) |

## Afgelezen waarden (Claude, 11 december 2026)

**Boom:** Site - Default: Monitors (0), Panels (0). Groep SHERPA (1): Monitors (0), Panels (1): SHERPA [7356108].
Er staan dus geen monitoren (binnenposten) in de utility.

| Tabblad | Instelling | Waarde |
|---|---|---|
| Information | Panel type | Touchscreen |
| | Name / Group name | SHERPA / SHERPA |
| | Serial number | 7356108 |
| | Welcome screen image | een eigen afbeelding (logo van het schip); het bronbestand is [onbekend] |
| Network | IPv6 link local address | FE80::20B:D6FF:FE70:3ECC |
| | Enable IPv4 | aan |
| | IPv4 address assignment | Static |
| | Address / Subnet mask / Gateway | 10.1.33.122 / 255.255.255.0 / 10.1.33.254 |
| | Primary / Secondary DNS | 10.1.12.10 / 10.1.12.11 |
| | Status | Address assigned ok, 10.1.33.122 |
| Video | Allow view video | aan |
| | Allow view video with audio | uit |
| | Allow view video with open door | uit |
| | Allow snapshot in call | aan |
| | Video image quality / lighting | High / Auto |
| | Camera pan / tilt | Centre / Centre |
| | Enable auxiliary camera | uit (camera port 554 ingevuld, verder leeg) |
| Sound | Touch tone / Door open tone | Beep / Beep |
| | Ring volume, Speaker volume, Touch tone volume | schuifbalken; zie foto 5 (niet als getal af te lezen) |
| Operation | Choose language | English (English) |
| | Set reader | Reader 1 |
| | Control unit serial number | eindigt op 876790; het eerste cijfer valt onder de muisaanwijzer, zie foto 6 [onbekend] |
| | Call timeout period / Door open time | 60 seconden / 7 seconden |
| | Group search mode | aan |
| | Use demo mode | uit |
| | Theme | White |
| | Display abc / Display 123 / Display photo image | aan / aan / aan |
| | Order by | Abc |
| | Auto brightness | uit |
| | Brightness | schuifbalk; zie foto 6 |
| | Scramble keys | uit |
| SIP | Panel extension | 222 |
| | Password | leeg veld op de foto (of er een wachtwoord is ingesteld: [onbekend]) |
| | Status | Registered |

**Siteniveau (foto 8 tot en met 10, afgelezen door Claude):**

| Tabblad | Instelling | Waarde |
|---|---|---|
| Security | Engineer code (applies to all detected devices) | knop Change...; de code zelf: `[geheim weggelaten]` |
| | Site management | knop Create... |
| | Require engineer access to edit monitor name and image | uit |
| SIP Account | Enable SIP / Use SIP server | aan / aan |
| | Server address / Port (Basic) | **10.1.44.20 / 5060** |
| | Use outbound proxy | uit (proxy 0.0.0.0, poort 5060) |
| | Advanced | niet vastgelegd [onbekend] |
| SIP Address Book | ID 1 | naam SHERPA, groep SHERPA, Extension / IP address **557** |

**Opvallend** (Gevonden, Claude, 11 december 2026):
- ~~Het SIP-tabblad toont geen adres van een SIP-server~~: het staat op siteniveau, SIP Account: **10.1.44.20:5060** (foto 9). Paneel: toestel 222; in het adresboek: SHERPA, 557. Wat 557 is (bijvoorbeeld het toestel dat gebeld wordt): [onbekend].
- De koppeling met Net2 loopt via "Control unit serial number" en "Reader 1": welke van de twee controllers (`.85` LD Crew
  Entrance of `.86` MD Crew Entrance) dat is: [onbekend]; na te kijken in Net2 aan de hand van het serienummer.
- Het eigen welkomstbeeld moet na een factory reset opnieuw worden geladen; het bestand is niet gevonden.

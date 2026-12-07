# Intern: TeamViewer-beveiligingsupdate TV-2026-1017 (week van 7 december 2026)

**Stand:** 7 december 2026 · **Bron:** mail van Dennie, 7 december 2026, 21:51
([mail/2026-12-07-teamviewer-beveiligingsupdate-tv-2026-1017.md](mail/2026-12-07-teamviewer-beveiligingsupdate-tv-2026-1017.md));
het portaal (SER-871 tot en met SER-882), opgevraagd door Claude op 7 december 2026. · **Opgesteld door:** Claude, op verzoek
van Losseny ("dit is meer intern aangezien het voor meerdere klanten is", 7 december 2026).

**Waarom dit bestand bestaat:** het lek in TeamViewer raakt alle klanten met TeamViewer en de eigen apparaten van DZT. Het
is een interne klus die over de klanten heen gaat; de dossiers per klant verwijzen hierheen.

## 1. Wat er speelt

*Gezegd* door Dennie (mail, 7 december 2026):
- Kritiek lek: bulletin TV-2026-1017, CVE-2026-125690, score 10 van 10; code uitvoeren op afstand op apparaten met een oude
  versie. Nog geen misbruik bekend.
- Opgelost in **15.84.7** (Windows); voor oude installaties 15.64.12 (Windows 7/8), 14.7.48883 of 13.2.36233.
- **Deze week** bij alle klanten bijgewerkt.
- "TeamViewer laat op oude versies alleen nog verbindingen toe van partners die al eerder verbonden waren."
- Dennie heeft zelf op dit moment geen TeamViewer-toegang.

## 2. Werkwijze (Dennie, letterlijk samengevat in volgorde)

1. Eerst een **tweede ingang** regelen en testen (VPN, RDP via VPN, AnyDesk, de Neryx-box, of iemand ter plaatse). Geen
   tweede ingang: niet op afstand bijwerken, maar een moment met iemand ter plaatse plannen.
2. Alle apparaten met TeamViewer bij de klant nalopen.
3. Bijwerken naar 15.84.7 en opnieuw verbinden.
4. In het ticket: welke apparaten, oude en nieuwe versie, welke tweede ingang.
5. Ticket op klaar; Dennie mailt de klant.

## 3. Tickets in het portaal (7 december 2026, alle op "triage", geen eigenaar)

| Ticket | Klant |
|---|---|
| SER-872 | Hoofdticket (doorgestuurde mail van TeamViewer); SER-871 is dezelfde mail |
| SER-873 | Freire |
| SER-874 | Evos |
| SER-875 | MY Sea Huntress |
| SER-876 | M/Y Treehouse |
| SER-877 | EGD |
| SER-878 | IJzer & Schroot Putten |
| SER-879 | Walrus (Diveboats) |
| SER-880 | Tata Steel |
| SER-881 | Louis Vuitton |
| SER-882 | Eigen DZT-apparaten (iedereen werkt zijn eigen TeamViewer bij) |

**Ontbreekt** (*Gevonden*, Claude, 7 december 2026): **MY Sherpa (Yacht Living Solutions)**. Volgens Dennie: "Mist er een
klant, maak dan een ticket zoals de andere en zet de TeamViewer-ID in de documentatie van het project." Ticket: nog niet
gemaakt.

## 3a. Tweede ingang per klant (portaal, 7 december 2026)

*Gevonden* door een agent van Claude in het portaal (tickets, projecten, logs), 7 december 2026, alleen lezen. De klantkaarten
konden niet worden bekeken. **Bij geen enkele klant staat een geteste tweede ingang vastgelegd**; de tickets SER-873 tot en
met SER-881 zijn lege sjablonen. Op AnyDesk en Headscale: geen treffers bij klanten.

| Ticket | Klant | Tweede ingang | Bekend contact in het portaal (rol); of die kan meekijken: niet nagevraagd | Zekerheid |
|---|---|---|---|---|
| SER-873 | Freire (nieuwbouwjacht) | Geen; Neryx wacht op een besluit over het air-gap-beleid (PRO-1308). Of er al TeamViewer draait: [onbekend] | Installateur aan boord; contact bij de partij van het air-gap-beleid | [onbekend] |
| SER-874 | Evos Rotterdam | Geen; een 4G-router voor de nieuwe server is nog niet geplaatst (project "Vervanging Server bij EVOS") | Contact bij Evos; projectcontact bij de IT-partij | [onbekend] |
| SER-875 | MY Sea Huntress | Neryx-box, maar de toegang op afstand is kapot (SER-339) | Bemanningslid via de WhatsApp-groep (SER-72) | [gecontroleerd] |
| SER-876 | M/Y Treehouse | Geen; geen contract, en zonder toestemming van de klant geen toegang (SER-165) | Loopt via Dennie | [onbekend] |
| SER-877 | EGD | Niets; project "Havenmeesterij" is leeg | Niets gevonden | [onbekend] |
| SER-878 | IJzer & Schroot Putten | Neryx op server en client (PRO-40); daarnaast een RMM-agent van de IT-partij (projectlog 1 december 2026). Of Neryx/Headscale een bruikbare ingang is: niet in de tickets (PRO-1317: "nog te verifiëren") | Iemand ter plaatse (projectlog 24 november 2026); de IT-partij | [gecontroleerd] dat er iets is; bruikbaarheid [onbekend] |
| SER-879 | Walrus (Diveboats) | Geen; eerder werk ging via de software engineer van de systeemintegrator (SER-133) | Projectmanager en software engineer van de systeemintegrator | *waarschijnlijk* |
| SER-880 | Tata Steel | Inlogprocedure in Notion ("Tata Steel Care"), alleen Edwin heeft toegang; de gegevens staan niet in 1Password en de accounts voor Jona en Losseny zijn nog niet aangevraagd (projectlog 30 november 2026, [gecontroleerd] door Claude op 7 december 2026). ~~Updates bij voorkeur tijdens een fabrieksstop; de volgende is 26 januari 2027~~ (fout van de agent: het log noemt de stop van 26 januari 2027 alleen voor een kopie van de back-up) | Contact bij Tata; contact bij de partner | [gecontroleerd], ongetest |
| SER-881 | Louis Vuitton | Geen; toegangsgegevens staan in de Drive-map van de opdrachtgever (SER-281). Nooit rechtstreeks met de eindklant | Projectmanager en administratie bij de opdrachtgever | [onbekend] |

**Gevolg** (*Gevonden*, Claude, 7 december 2026): volgens de werkwijze van Dennie ("Geen tweede ingang? Dan niet op afstand
updaten, maar een moment plannen met iemand ter plaatse") kan bij geen klant direct op afstand worden bijgewerkt. Botsing:
~~Tata Steel wil updates tijdens een fabrieksstop (26 januari 2027), Dennie wil het deze week.~~ (vervallen 7 december
2026: niet in het projectlog). Treehouse nagelezen in SER-165 [gecontroleerd]: "Geen systeemtoegang zonder toestemming";
"Bestaande credentials zijn geen grondslag".

## 4. Wat Losseny er al van merkt

- **MY Sherpa:** op 7 december 2026 "toegang geblokkeerd" op beide NUC's, ook na het bijwerken van de kantoor-pc (van 15.84.6
  naar 15.84.7 of nieuwer). *Waarschijnlijk* draaien de NUC's een oude versie die alleen eerdere partners toelaat. Zie
  [../my-sherpa/my-sherpa.md](../my-sherpa/my-sherpa.md) §2g.
- **SER-882, eigen apparaten:** de Windows-pc op kantoor is bijgewerkt (7 december 2026). Op de Mac van Losseny staat nog
  **15.64.3** (april 2025) [gecontroleerd 7 december 2026]; nog bijwerken.

## 5. Acties

| Id | Actie | Eigenaar | Stand |
|---|---|---|---|
| TV-01 | TeamViewer op de Mac bijwerken (SER-882) | Losseny | open |
| TV-02 | Ticket voor de MY Sherpa aanmaken, zoals de andere | Losseny (toegezegd in de mail aan het team, 7 december 2026) | open |
| TV-03 | Bij de Sherpa: iemand aan boord laat TeamViewer op beide NUC's bijwerken (tweede ingang = iemand aan boord) | Losseny, via de groep | gevraagd in de WhatsApp-groep op 7 december 2026 (Losseny; het bericht met uitleg over het lek); antwoord: [onbekend] |
| TV-04 | Een of meer klanttickets oppakken ("Ik pak hem op") | team | open |

## Logboek

- **7 december 2026** (Losseny vroeg, Claude schreef): eerste versie; de TeamViewer-tekst uit het Sherpa-dossier hierheen
  gehaald.
- **7 december 2026** (Losseny vroeg; agent van Claude zocht in het portaal): §3a, de tweede ingang per klant.
- **7 december 2026** (Losseny vroeg waar de punten vandaan kwamen; Claude las SER-165 en het projectlog van Tata Steel na):
  Treehouse klopt; de fabrieksstop bij Tata Steel was een fout van de agent en is doorgestreept.
- **7 december 2026** (Losseny vroeg waar "wie kan meekijken" vandaan kwam; Claude las SER-72, SER-133, SER-281 en de
  projecten van Putten, Evos en Freire na): de contacten kloppen, maar het zijn contacten, geen bevestigde mensen die
  kunnen meekijken; de kolom heet nu "bekend contact". Ook in het concept aan het team aangepast.
- **7 december 2026** (verstuurd door Claude op verzoek van Losseny): antwoord aan het team op de mail van Dennie, aan
  Dennie, cc Mahir, Jona en Edwin (Gmail-bericht `1a252a628efdd3bc`): het vooronderzoek per klant (§3a), de vraag of iemand al
  een tweede ingang kent, de kantoor-pc bijgewerkt, en drie punten (Tata Steel aan Edwin, Treehouse aan Dennie, ticket voor de
  Sherpa door Losseny).

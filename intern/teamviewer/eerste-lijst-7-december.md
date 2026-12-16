# TeamViewer TV-2026-1017: eerste lijst van 7 december 2026 (vervallen)

> Afgesplitst van [teamviewer.md](teamviewer.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 3. Tickets in het portaal (7 december 2026, alle op "triage", geen eigenaar) ~~(vervallen 8 december 2026: zie §1a)~~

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

## 3a. Tweede ingang per klant (portaal, 7 december 2026) ~~(vervallen 8 december 2026: de lijst en de werkwijze van Dennie in §1a gaan voor)~~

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
  [../../klanten/my-sherpa/net2/verkenning.md](../../klanten/my-sherpa/net2/verkenning.md) §2g.
- **SER-882, eigen apparaten:** de Windows-pc op kantoor is bijgewerkt (7 december 2026). Op de Mac van Losseny staat nog
  **15.64.3** (april 2025) [gecontroleerd 7 december 2026]; nog bijwerken.

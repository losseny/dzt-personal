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
| TV-02 | Ticket voor de MY Sherpa aanmaken, zoals de andere | [onbekend]; voorstel Losseny | open |
| TV-03 | Bij de Sherpa: iemand aan boord laat TeamViewer op beide NUC's bijwerken (tweede ingang = iemand aan boord) | Losseny, via de groep | gevraagd in de WhatsApp-groep op 7 december 2026 (Losseny; het bericht met uitleg over het lek); antwoord: [onbekend] |
| TV-04 | Een of meer klanttickets oppakken ("Ik pak hem op") | team | open |

## Logboek

- **7 december 2026** (Losseny vroeg, Claude schreef): eerste versie; de TeamViewer-tekst uit het Sherpa-dossier hierheen
  gehaald.

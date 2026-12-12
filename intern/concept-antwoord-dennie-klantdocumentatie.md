# Concept: antwoord aan Dennie over de klantdocumentatie in Drive

- **Wat het is:** concept van het antwoord van Losseny op de mail van Dennie van 11 december 2026, 10:00, "Klantdocumentatie
  in Drive: hoe ik het nu heb, wat vind jij?" ([mail](mail/2026-12-11-klantdocumentatie-drive-dennie.md), thread-id
  `1a2645510d956667`).
- **Gebaseerd op:** [klantdocumentatie-bespreking.md](klantdocumentatie-bespreking.md) §6 (de antwoorden van Losseny van
  12 december 2026) en de bevindingen in §3.
- **Opgesteld door:** Claude, 12 december 2026, op verzoek van Losseny (*"ja stel het antwoord aan Dennie op"*).
- **Verstuurd** door Claude op verzoek van Losseny (*"Het oudste concept"*), zaterdag 12 december 2026, rond 15:45 (bericht `1a26aa55532cef36`, thread `1a2645510d956667`), versie 6.
- **Versie 6** (12 december 2026, na het nalopen van alle concepten; Losseny: *"ja pas die vier punten aan in de concepten"*): openingszin weg; IP-adressen "in Secrets Manager van Bitwarden". Bijgewerkt in Gmail (zelfde concept-id).
- **Stand:** versie 5, 12 december 2026. **Als concept in Gmail gezet** door Claude, 12 december 2026, op verzoek van Losseny (*"houd het bij handleidingen en zet het in Gmail"*): antwoord in de thread `1a2645510d956667`, concept-id `r7200244295629238791`. Niet verstuurd; versturen doet Losseny.
- **Opmerkingen Losseny op versie 2** (12 december 2026): *"jona als medewerker eruit halen dat is al algemene kennis binen dzt"*; *"datasheets zijn vooral excel bestand met indelingen van de infrastructuur en configs van de cameras van de klant, das klant specifiek"*; *"ik denk dat de wachtwoorden en secrest gedeelte beter in de mail over kluis moet en dat we hier kort zeggen dat het een probleem is en dat ik dit in een ander mail bespreek"*. Op versie 3: *"datasheets in gedeeld met klant, IP benoemen en zeggen dat het bitwarden gezet kan worden"*. Over installatiebestanden, software en firmware (na een voorstel van Claude om ze in de leveranciersmap te zetten): *"nee de hoeft niet in drive. is ook niet nodig"*; de zin erover is uit de mail gehaald. De punten over de kluis staan nu in [punten-mail-kluis.md](punten-mail-kluis.md).
- **Opmerkingen Losseny op versie 1** (12 december 2026): *"sherpa werk op mijn laptop gaat uiteindelijk naar hert portaal zodra ik klaar ben dat was mijn vanaf het begin"*; *"ook wel handig om een voorstel van de drive structuur te maken"*; *"hetzner of dezelfde manier waarop neryx gehost wordt"*; *"laatste zin van jona mag eruit"*.

---

**Aan:** Dennie
**Onderwerp:** Re: Klantdocumentatie in Drive: hoe ik het nu heb, wat vind jij?

Hoi Dennie,

**Het uitgangspunt**

Bij een storing is zoeken nu lastig: de informatie staat verspreid over Drive, het portaal, mail, WhatsApp en plekken waar
niets is vastgelegd. Mijn voorstel is dat we vastleggen in het portaal. Het portaal is de ingang
en de leidende plek voor tekst en gegevens; Drive is er voor bestanden (tekeningen, foto's, pdf's, exports), met een link
vanuit het project. Dat helpt ook bij ISO 27001: één plek waar je kunt aantonen wat er staat, wie het wijzigde en wie
erbij kan.

**1. Werkt dit in de praktijk?**

Ik werk liever direct in het portaal dan in de sheet, bij installatie en bij support. Dan kan Claude er ook overal bij,
via de koppeling. De map zelf heb ik nog niet gebruikt.

**2. Mis je iets, of is iets overbodig?**

- **De werklijst-sheet kan weg.** Hij legt grotendeels hetzelfde vast als Documentatie in het portaal (naam, merk, model,
  serie, status, notitie). Dat is het dubbele werk dat je zelf ook noemt. Wel moet de stand voor de klant (Voortgang, My
  DZT, de status-pdf) dan uit het portaal komen in plaats van uit de sheet.
- **Handleidingen niet per project, maar per merk.** De stappen (bijvoorbeeld de firmware van een Paxton Entry bijwerken)
  in de kennisbank, de pdf van de fabrikant in een Drive-map per merk. Bij de klant alleen wat klantspecifiek is, met een
  verwijzing naar de werkinstructie.
- **Wat ik mis:**
  1. werkinstructies per klant (zoals het runbook van de Sherpa); daar is nu geen plek voor;
  2. de vorige waarde na een wijziging: past iemand in Documentatie een IP of instructie aan, dan zegt de audit alleen dat
     het veld veranderde, niet wat er stond. Dat zou ik in het portaal oplossen met een geschiedenis per veld;
  3. een overzicht van de besluiten per project, met het waarom;
  4. een vaste plek voor metingen en verslagen;
  5. een afspraak welke plek leidend is als twee bronnen elkaar tegenspreken.

**Voorstel voor de Drive-structuur**

Zonder sheet en met de handleidingen per merk zou de structuur er zo uitzien. De datasheets (de Excel-bestanden met de
indeling van de infrastructuur en de configuratie van de camera's) zijn klantspecifiek en gaan bij de overdracht naar de
klant:

```
DZT Klantdocumentatie
└── <Klant>
    └── <Project>
        ├── <Klant> – Gedeeld met klant      (pas delen bij de overdracht)
        │   ├── 01 Tekeningen en schema's
        │   ├── 02 Datasheets                (Excel: indeling van de infrastructuur, configuratie van de camera's)
        │   ├── 03 Foto's
        │   └── 04 Rapporten en oplevering
        └── <Klant> – Intern DZT (nooit delen)
            ├── Configuratie en back-ups
            ├── Exports en metingen          (ruwe bestanden, zoals een nulmeting)
            └── Werkbestanden

DZT Leveranciers                             (generiek, per merk)
└── <Merk>, bijvoorbeeld Paxton of Milestone
    └── Handleidingen                        (de pdf's van de fabrikant)
```

De tekst (stand van het systeem, werkinstructies, besluiten, logboek) staat in het portaal bij het project, met een link
naar deze map.

Eén punt: in je kennisartikel staat dat er geen IP-adressen in de map komen, maar de datasheets bevatten die meestal wel.
Die kunnen in Secrets Manager van Bitwarden, met in de datasheet een verwijzing ernaar.

**3. Komt de informatie bij de juiste mensen?**

- **Team en support:** het portaal als enige ingang, met de link naar de Drive-map voor bestanden.
- **Stagiairs:** Documentatie lezen, zonder wachtwoorden en toegang.
- **Partners:** alleen lezen in hun eigen project; wachtwoorden alleen in overleg met ons en per klus (meer daarover in de
  mail over de kluis).
- **Klant:** de lopende stand via My DZT; de map "Gedeeld met klant" pas bij de overdracht.
- **Klantrapporten:** nu ziet iedereen met een account ze. Liever per project of rol, met een indeling openbaar, intern of
  vertrouwelijk.

**4. Waar gaat het mis?**

- **Discipline:** het grootste risico is dat niet alles in het portaal komt. Mijn voorstel: het makkelijk maken (via Claude
  in het projectlog), vaste momenten (een ticket sluiten met een korte opmerking, zoals Jona voorstelt; een klus is pas af
  als log en Documentatie bijgewerkt zijn; in de stand-up de vraag "staat het in het portaal?") en zichtbaar maken als het
  niet gebeurt (uren op een project zonder logregel die dag als signaal).
- **Wachtwoorden en geheimen:** die staan nu op drie plekken (1Password volgens het teamdocument, de kluis van het portaal
  en "later Bitwarden" in het kennisartikel). Dat is een probleem dat we snel moeten oplossen. Ik bespreek het in een
  aparte mail over de kluis.

**Vraag aan jou**

Kun jij de geschiedenis per veld in Documentatie en de stand voor de klant uit het portaal (in plaats van de sheet)
inplannen?

Groet,
Losseny

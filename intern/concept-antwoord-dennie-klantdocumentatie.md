# Concept: antwoord aan Dennie over de klantdocumentatie in Drive

- **Wat het is:** concept van het antwoord van Losseny op de mail van Dennie van 11 december 2026, 10:00, "Klantdocumentatie
  in Drive: hoe ik het nu heb, wat vind jij?" ([mail](mail/2026-12-11-klantdocumentatie-drive-dennie.md), thread-id
  `1a2645510d956667`).
- **Gebaseerd op:** [klantdocumentatie-bespreking.md](klantdocumentatie-bespreking.md) §6 (de antwoorden van Losseny van
  12 december 2026) en de bevindingen in §3.
- **Opgesteld door:** Claude, 12 december 2026, op verzoek van Losseny (*"ja stel het antwoord aan Dennie op"*).
- **Stand:** versie 2, 12 december 2026, na de opmerkingen van Losseny; nog niet in Gmail gezet, niet verstuurd.
- **Opmerkingen Losseny op versie 1** (12 december 2026): *"sherpa werk op mijn laptop gaat uiteindelijk naar hert portaal zodra ik klaar ben dat was mijn vanaf het begin"*; *"ook wel handig om een voorstel van de drive structuur te maken"*; *"hetzner of dezelfde manier waarop neryx gehost wordt"*; *"laatste zin van jona mag eruit"*.

---

**Aan:** Dennie
**Onderwerp:** Re: Klantdocumentatie in Drive: hoe ik het nu heb, wat vind jij?

Hoi Dennie,

Dank voor je vraag. Ik heb je opzet bekeken (de map van de MY Sherpa, het kennisartikel en de code van het portaal van
11 december) en het naast mijn eigen werk gelegd. Mijn antwoord op je vier vragen, daarna een paar vragen aan jou.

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

Zonder sheet en met de handleidingen per merk zou de structuur er zo uitzien:

```
DZT Klantdocumentatie
└── <Klant>
    └── <Project>
        ├── <Klant> – Gedeeld met klant      (pas delen bij de overdracht)
        │   ├── 01 Tekeningen en schema's
        │   ├── 02 Foto's
        │   └── 03 Rapporten en oplevering
        └── <Klant> – Intern DZT (nooit delen)
            ├── Configuratie en back-ups
            ├── Exports en metingen          (ruwe bestanden, zoals een nulmeting)
            └── Werkbestanden

DZT Leveranciers                             (generiek, per merk)
└── <Merk>, bijvoorbeeld Paxton of Milestone
    └── Handleidingen en datasheets          (de pdf's van de fabrikant)
```

De tekst (stand van het systeem, werkinstructies, besluiten, logboek) staat in het portaal bij het project, met een link
naar deze map. Waar installatiebestanden, software en firmware komen, laat ik aan jou; in je kennisartikel staat dat ze
niet in de klantmap horen.

**3. Komt de informatie bij de juiste mensen?**

- **Team en support:** het portaal als enige ingang, met de link naar de Drive-map voor bestanden.
- **Stagiairs:** Documentatie lezen, zonder wachtwoorden en toegang. Jona zou ik als medewerker behandelen.
- **Partners:** alleen lezen in hun eigen project; wachtwoorden alleen in overleg met ons en per klus, niet altijd. Nu kan
  een partner in Documentatie een wachtwoord laten tonen.
- **Klant:** de lopende stand via My DZT; de map "Gedeeld met klant" pas bij de overdracht.
- **Klantrapporten:** nu ziet iedereen met een account ze. Liever per project of rol, met een indeling openbaar, intern of
  vertrouwelijk.

**4. Waar gaat het mis?**

- **Discipline:** het grootste risico is dat niet alles in het portaal komt. Mijn voorstel: het makkelijk maken (via Claude
  in het projectlog), vaste momenten (een ticket sluiten met een korte opmerking, zoals Jona voorstelt; een klus is pas af
  als log en Documentatie bijgewerkt zijn; in de stand-up de vraag "staat het in het portaal?") en zichtbaar maken als het
  niet gebeurt (uren op een project zonder logregel die dag als signaal).
- **Wachtwoorden:** die staan nu op drie plekken (1Password volgens het teamdocument, de kluis van het portaal en "later
  Bitwarden" in het kennisartikel). Die keuze moeten we snel maken. Mijn voorkeur is één kluis: Bitwarden, voor de interne
  wachtwoorden, voor wachtwoorden die we via het portaal tijdelijk delen met klanten of installateurs en later ook voor
  de geheimen van Neryx (Secrets Manager).

**Vragen aan jou**

1. Is het zo bedoeld dat een partner in Documentatie wachtwoorden kan laten tonen?
2. Eist een klant (bijvoorbeeld in een tender) dat de gegevens bij DZT zelf blijven? Dat bepaalt of de kluis in de cloud
   van Bitwarden (EU) kan, of dat we hem zelf hosten: bij een provider zoals Hetzner, of op dezelfde manier als Neryx (op
   kantoor, beheer via Headscale). Alleen via VPN, zoals in het voorstel van Jona, werkt voor het team, maar niet voor
   installateurs die we een wachtwoord willen sturen.
3. Hoe tonen we via het portaal tijdelijk een wachtwoord: met een Send-link uit Bitwarden (de server moet dan op internet
   staan), of laat het portaal het zelf zien via Secrets Manager (dan hoeft alleen het portaal op internet)?
4. Kun jij de geschiedenis per veld in Documentatie en de stand voor de klant uit het portaal (in plaats van de sheet)
   inplannen?

Groet,
Losseny

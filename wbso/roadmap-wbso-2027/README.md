# De roadmap voor SubVice, versie van 9 december 2026

**Stand:** 9 december 2026: ~~de tekst en de pagina zijn gemaakt; de pdf is nog niet gemaakt en nog niet nagekeken~~ de
pdf is gemaakt (`Neryx-Roadmap-WBSO-2027.pdf`, versie 4) en de opmaak is in orde. **Niets is verstuurd.** Losseny heeft de
tekst van T4 en T5, de tijdlijn en de twee nieuwe zinnen nog niet bevestigd.

**Waarom deze map bestaat:** Dennie legde de WBSO op 7 december 2026 bij Losseny; Losseny rondt de Technology Roadmap voor
2027 af en stuurt hem naar Thomas van SubVice (taak 6 in [../../development/neryx/taken.md](../../development/neryx/taken.md)). Het bronbestand
van de versie van 6 december 2026 staat bij Dennie; hier staat een nieuwe versie die Losseny zelf kan aanpassen. Gemaakt
door Claude op 9 december 2026, nadat Losseny vroeg wat de volgende stap was. Eerst geprobeerd via het portaal; dat
weigerde het document ("Een klantdocument noemt geen leverancier", *waarschijnlijk* om het woord Milestone) en Losseny
vroeg waarom het in het portaal moest. Daarom lokaal, met de huisstijl uit de repo `dzt-style` (commit `823ea10`).

## Wat er in deze map staat

| Bestand | Wat |
|---|---|
| `inhoud.json` | De tekst van het document. **Alleen hier aanpassen** |
| `maak.py` | Maakt van `inhoud.json` de pagina `roadmap-wbso-2027.html` |
| `roadmap-wbso-2027.html` | De pagina (gemaakt door `maak.py`; niet met de hand aanpassen) |
| `Neryx-Roadmap-WBSO-2027.pdf` | **De pdf van versie 4**, door Losseny opgeslagen op 9 december 2026 om 10:40 en door Claude bekeken: negen pagina's, de opmaak is in orde. Dit is het bestand dat naar Thomas kan, zodra Losseny T4, T5 en de tijdlijn heeft bevestigd. Dezelfde pdf staat in de roadmap als bron B53 |
| `dzt-style.css`, `logo-icon.png` | Kopie uit de repo `dzt-style` |
| `Neryx-Roadmap-WBSO-2027-zelfstandig.html` | Dezelfde pagina met de stijl en het logo erin, als één bestand. Gemaakt op 9 december 2026 om naar Losseny te sturen, omdat een pdf maken in de sessie van Claude niet lukte (ook niet met het commando hieronder, en niet met de webweergave van macOS: de sessie heeft geen scherm). Open het in een browser en sla op als pdf. Na een wijziging in `inhoud.json` klopt dit bestand niet meer |

## Zo maak je de pdf

Vanuit deze map:

```bash
python3 -I maak.py
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer \
  --print-to-pdf="$PWD/Neryx-Roadmap-WBSO-2027.pdf" "file://$PWD/roadmap-wbso-2027.html"
```

Of: open `Neryx-Roadmap-WBSO-2027-zelfstandig.html` in Chrome, Cmd+P, "Opslaan als pdf", marges "Standaard",
achtergrondafbeeldingen aan, en **"Kop- en voetteksten" uit**. Staat dat laatste aan, dan komt op elke pagina de datum en
het adres van de pagina te staan; dat hoort niet in een stuk voor een derde.
In de sessie van Claude van 9 december 2026 stopte Chrome met een fout; de pdf is daardoor niet gemaakt en niet gezien.

## Wat er anders is dan in de versie van Dennie van 6 december 2026

De tekst van 6 december 2026 staat letterlijk in de roadmap (`~/Projects/roadmap`, bron B46). Alles wat hier niet staat,
is woordelijk overgenomen.

| # | Waar | Was | Is nu | Waarom |
|---|---|---|---|---|
| 1 | Wie en hoeveel, de tabel | Een rij voor de collega die officieel nog stage loopt, met naam | Een rij "Tweede ontwikkelaar", onderaan, zonder naam: komt naar verwachting in het tweede kwartaal van 2027 in dienst, uren tellen vanaf dat moment | De zin erboven zegt "medewerkers in dienst". Thomas (7 december 2026): stage-uren niet meenemen |
| 2 | T2 en T5, "Planning en wie" | "Losseny Diaby, vanaf Q2 met" de collega, bij naam | "Losseny Diaby, en de tweede ontwikkelaar zodra hij in dienst is" | Hetzelfde |
| 3 | T3, probleemstelling | Onderscheiden van een geminimaliseerd venster, een offline camera of een overbelaste werkplek | Erbij: "en een camera die alleen bij beweging beeld stuurt en dus terecht stilstaat" | Dat geval hoort bij het knelpunt (roadmap, K-4) en ontbrak |
| 4 | T1, probleemstelling | "Voor herstel en overname is een realtime beeld nodig" | "Voor herstel is een realtime beeld nodig" | De overname door de box staat niet in deze aanvraag |
| ~~5~~ | Uitgangssituatie | Eindigt bij "niet in het veld beproefd" | **Vervallen op 10 december 2026** (besluit Losseny: "je hoeft nergens bij te zetten dat we de kennis gaan gebruiken van de prototype. we gaan het gewoon goed en beter onderzoeken, zoals de wbso van ons vraagt"); de tekst eindigt weer zoals bij Dennie. Was: twee zinnen erbij: "Het prototype is niet de basis waarop wordt voortgebouwd. Voor het werk in 2027 wordt het platform opnieuw opgezet, met de kennis uit het prototype." | Besluit Dennie, 7 december 2026: "v2.0 moet vanaf scratch met de kennis van V1.0" |
| 6 | Omslag | "Vervangt de versies van 2 en 4 december 2026 · Technische check: Losseny Diaby, 5 december 2026" | "Vervangt de versies van 2, 4 en 6 december 2026 · Technische check: Losseny Diaby" (zonder datum) | Losseny heeft T4 en T5 nog niet zelf gelezen; de datum komt erbij als hij dat heeft gedaan |
| 7 | Tijdlijn | Een tabel met gekleurde balken | Een tabel met de woorden "onderzoek" en "ontwikkelwerk" per kwartaal | De balken waren niet te zien bij het uitlezen van de pdf. **De rij "Testopstelling en melding aan het portaal" staat nu alleen in Q1; dat is een aanname van Claude. Nakijken in de pdf van Dennie** |
| 8 | Opmaak | De opmaak van Dennie | De huisstijl uit `dzt-style`, opnieuw opgebouwd | Het bronbestand staat bij Dennie. Het ziet er dus niet precies hetzelfde uit |

## Wat Losseny nog moet doen voordat het weggaat

- [ ] De pdf maken en nakijken: koppen niet afgebroken, tabellen passen, geen lege pagina's.
- [ ] T4 ("neemt de camera echt op") en T5 ("een service die draait, werkt ook") zelf lezen; daarna de datum van de
      technische check in `inhoud.json` zetten (veld `meta`).
- [ ] De acht wijzigingen hierboven nalopen, vooral 5 (de zinnen over het opnieuw opzetten) en 7 (de tijdlijn).
- [ ] Versturen aan Thomas, met Dennie in cc, uiterlijk vrijdag 11 december 2026.

## Logboek

- **9 december 2026** (Losseny vroeg wat de volgende stap was; Claude maakte de map): eerste versie van de tekst en de
  pagina. De pdf is niet gemaakt (Chrome stopte met een fout in de sessie van Claude).
- **9 december 2026, later** (Losseny maakte zelf een pdf, `~/Documents/Neryx-platform 2027 · DZ Technologies.pdf`, 09:32;
  Claude bekeek hem): de tekst klopte, de opmaak niet. Gevonden: op elke pagina de kop- en voettekst van de browser met
  het adres `http://localhost:63342/…`; een lege pagina 6 tussen T2 en T3; vier tegels van ongelijke breedte; tabeltekst
  groter dan de gewone tekst en tussenkopjes zonder witruimte. Hersteld in `maak.py`; `maak.py` maakt nu ook de
  zelfstandige pagina. ~~**De herstelde versie is nog niet als pdf bekeken.**~~ De pdf van 09:32 niet versturen.
- **9 december 2026, 09:54** (Losseny maakte de pdf opnieuw; Claude bekeek hem): de lege pagina is weg en de tegels,
  tabellen en kopjes zijn goed. Nog niet goed: de kop- en voettekst van de browser staat er nog (het vinkje in het
  afdrukvenster moet uit; de instelling in de pagina houdt het niet tegen); de tabel "Wie en hoeveel" brak af over twee
  pagina's; het kopje "Uitgangssituatie" stond los onderaan pagina 1; de tekst in de vierde tegel stak buiten de rand.
  De laatste drie hersteld in `maak.py` (een tussenkop blijft bij zijn tekst; de secties "Het platform in onderdelen" en
  "Wie en hoeveel" blijven elk bij elkaar, veld `bijeen` in `inhoud.json`). ~~**Deze versie is nog niet als pdf bekeken.**~~
- **9 december 2026, 10:27** (Losseny maakte de pdf met Chrome, `~/Downloads/Neryx-platform 2027 · DZ Technologies.pdf`;
  Claude bekeek hem): de kop- en voettekst van de browser is weg, geen lege pagina, de tussenkop staat bij zijn tekst, de
  tekst klopt op alle negen pagina's. Nog drie schoonheidsfouten: de tabel "Wie en hoeveel" brak nog af (het veld
  `bijeen` werkte daar niet in Chrome); het logo en de regel ernaast stonden onder elkaar; het woord in de vierde tegel
  stak buiten de rand. Hersteld: "Wie en hoeveel" begint nu op een nieuwe pagina, het briefhoofd staat vast naast elkaar,
  en het lange woord heeft een afbreekpunt. ~~**Deze versie (4) is nog niet als pdf bekeken.**~~
- **9 december 2026, 10:40** (Losseny sloeg versie 4 op als pdf; Claude bekeek hem): de opmaak is in orde op alle negen
  pagina's. Op verzoek van Losseny (*"move hem naar dzt roadmap en personal"*) staat de pdf nu hier
  (`Neryx-Roadmap-WBSO-2027.pdf`) en in de roadmap (bron B53); uit Downloads is hij weggehaald. **Nog niet verstuurd.**
  Nog te bevestigen door Losseny: de tekst van T4 en T5, de tijdlijn, en de twee nieuwe zinnen onder "Uitgangssituatie".

**10 december 2026** (Losseny vroeg om de komma's voor "en" te verbeteren en de pdf opnieuw te maken; Claude):
- Alle komma's voor "en" weg (17). Drie zinnen anders opgebouwd: T2 Oplossingsrichting (eerst de PoE-poort, dan waar nodig
  een herstart), T2 nameting ("uit- en aanzetten", "of de camera ... en of de services ..."), T5 Testaanpak (twee zinnen).
- Doorzocht op de zin over het prototype en varianten ("opnieuw opgezet", "kennis uit het prototype", "vanaf scratch",
  "voortgebouwd"): **niet meer aanwezig**. Het woord "prototype" staat nog drie keer als beschrijving van wat er nu is
  (tegel op de omslag, Uitgangssituatie, voorbeeld in T4); Losseny beslist of dat zo blijft.
- De pagina's opnieuw gemaakt. **De pdf kon Claude niet maken** (Chrome stopt in de sessie, exitcode 134). De oude pdf (van
  vóór deze wijzigingen) is uit de map gehaald om te voorkomen dat hij per ongeluk wordt verstuurd; hij staat nog in git.
  Nieuwe pdf: `Neryx-Roadmap-WBSO-2027-zelfstandig.html` in Chrome openen, Cmd+P, "Opslaan als pdf", marges "Standaard",
  "Kop- en voetteksten" uit, opslaan als `Neryx-Roadmap-WBSO-2027.pdf` in deze map.

**10 december 2026, later** (besluiten Losseny: "ik denk niet dat we prototype uberhaupt moeten vermelden"; voorstellen 1 en 3
"zijn goed"; de Uitgangssituatie zonder losse onderdelen, "doe b"). Claude paste aan:
| # | Waar | Was | Is nu |
|---|---|---|---|
| 9 | Omslag, tegel | Uitgangssituatie · Prototype · haalbaarheidsonderzoek | Uitgangssituatie · Niet aangetoond · werkingsprincipe nog open |
| 10 | Uitgangssituatie | De alinea over het prototype en de losse onderdelen (herstelmechanisme dat uit staat, periodiek ophalen, één cameramerk, één switchfamilie) | "Voor de vraagstukken hieronder bestaat nog geen werkende oplossing. Per vraagstuk staat beschreven wat er nu wel en niet kan en waar de technische onzekerheid zit." |
| 11 | T2, technische knelpunten | (niet aanwezig; stond in de Uitgangssituatie) | Nieuw punt: "Een herstart via de camera zelf werkt nu voor één merk en het schakelen van een PoE-poort voor één switchfamilie. Geen van beide is in het veld beproefd." |
| 12 | T4, probleemstelling | "In het prototype meldden 88 camera's ..." | "In de praktijk zagen we 88 camera's die ... meldden ..." |

Gecontroleerd in `inhoud.json` en in beide pagina's: "prototype" komt niet meer voor, ", en" ook niet. De pdf moet nog door Losseny
worden gemaakt; daarna de pdf zelf nog doorzoeken. Let bij de pdf op de tegel "Niet aangetoond": de waarde staat op één regel
en kan in een smalle tegel worden afgekapt.

**10 december 2026, avond** (Losseny controleerde de pdf met Claude; besluiten Losseny "a en ja"):
| # | Waar | Was | Is nu |
|---|---|---|---|
| 13 | Omslag, tegel | Niet aangetoond · werkingsprincipe nog open (werd in de pdf afgekapt tot "Niet aangeto") | Open · werkingsprincipe niet aangetoond |
| 14 | Kop, voettekst, technische check | 9 december 2026; technische check zonder datum | 11 december 2026; "Technische check: Losseny Diaby, 11 december 2026" (Losseny heeft T4 en T5 gelezen) |

De pdf van 20:57 is daarmee verouderd; Losseny maakt hem opnieuw.

**10 december 2026, avond:** wijziging 7 nagekeken in Dennie's pdf van 6 december 2026 (Google Drive,
"Neryx-Roadmap-WBSO 2027 (6 december 2026).pdf"): de lichte balk van "Testopstelling en melding aan het portaal" loopt over
**Q1 en Q2**, niet alleen Q1. Verbeterd. De andere rijen kloppen (T1, T3, T4: Q1 tot en met Q3; T5, T2: Q2 tot en met Q4).
De pdf van 21:01 is daarmee verouderd; Losseny maakt hem opnieuw.

**10 december 2026, laatste controle** (besluiten Losseny: "a, voer 2 en 3 door en haal gewoon weg"):
- De uren van Mahir blijven "in te vullen met SubVice" (zoals bij Dennie; bewust open voor het gesprek met Thomas).
- "stilte-drempel" wordt "stiltedrempel" (T5).
- Twee lange zinnen gesplitst: T2, knelpunt 3 ("... meer stilleggen dan bedoeld. Een apparaat met meerdere kanalen ...")
  en T3, knelpunt 2 ("... op het scherm ziet. Het is nooit getest met echt camerabeeld.").
- "gewoon" weg op pagina 2 ("zijn ontwikkelwerk") en in T2 ("is ontwikkelwerk").
De pdf van 21:03 is daarmee verouderd; Losseny maakt hem opnieuw.

**10 december 2026, rond 21:20:** verstuurd aan Thomas Boerrigter (SubVice), cc Dennie en Arjan Kroes, met de pdf van 21:12 (commit `870c8de`). Wacht op Thomas.

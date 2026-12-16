# Bijlage bij mail 2 (concept): de vraagstukken, de twijfelgevallen en de uren

- **Wat het is:** het overzicht dat bij mail 2 aan Dennie hoort. **Niet verstuurd.** Opgesteld door Claude op 5 december
  2026, uit `~/Projects/roadmap/wbso/beoordeling-knelpunten.md` (de oordelen van Losseny van 5 december 2026) en
  `internal/neryx-urenraming.md` (raming van Claude).
- **Zonder klantnamen**, zodat het later als basis kan dienen voor wat naar SubVice gaat. Het is nu een stuk voor Dennie,
  niet voor een derde.
- **Vóór het versturen zelf doen:** de uren nalopen en door je eigen raming vervangen waar je anders denkt; beslissen of je
  dit als bijlage stuurt of in een gesprek doorloopt.
- **Vorm:** als dit een opgemaakt document wordt, hoort het in DZT-style (repo `dzt-style`).

---

# Neryx en de WBSO: de vraagstukken na de technische check

*Stand 5 december 2026. De oordelen zijn van Losseny; het is geen oordeel van RVO of SubVice. De uren zijn een eerste
raming.*

## 1. Tien vraagstukken die te verdedigen zijn

Elk is langs vier vragen gelegd: wat lukt er technisch niet, is het meer dan een bekende interface aanroepen, is het meer
dan een bekende techniek toepassen, en is het aan te tonen met een proef die nog niet is gedaan.

| | Vraagstuk | Waar het om gaat | In het document | Onderzoek (uur, raming) |
|---|---|---|---|---|
| 1 | Een toestand die aantoonbaar klopt | Eén toestand per camera uit gebeurtenissen en opgevraagde toestand, ook na een onderbreking die Milestone niet kan hervatten, bij metingen die te laat aankomen, en op de versies die klanten draaien | T1 | 160 tot 280 |
| 2 | Bevroren beeld | Vaststellen dat het beeld bevroren is terwijl de camera online lijkt: aan de serverkant, en op de werkplek (ziet de operator een lopend beeld) | T3 | 160 tot 300 |
| 3 | Herstel dat veilig is en werkt | Vooraf vaststellen wat een herstelactie raakt; achteraf aantonen dat de actie de oorzaak was van het herstel | T2, zonder het deel vooraf | 200 tot 340 |
| 4 | Privacyzones op tijdschema | Zones afdekken en vrijgeven op een systeem dat volgens Milestone niet tegen vaak wisselen kan | T8 | 80 tot 160 |
| 5 | Waar zit de storing en waardoor | De schakel aanwijzen, van camera tot scherm, uit signalen die elkaar tegenspreken en logs zonder vaste opmaak | T7, in 2028 | 200 tot 360 |
| 6 | Neemt de camera echt op | Afleiden wat een camera volgens de regels moet opnemen, en aantonen dat hij dat doet | nee | 120 tot 200 |
| 7 | Uitlezen binnen grenzen | Milestone van buitenaf volledig uitlezen met alleen de nodige rechten en een begrensde belasting | nee | 140 tot 260 |
| 8 | Een service die draait maar niets doet | Vaststellen dat een service die "Running" meldt ook werkelijk verwerkt | nee | 80 tot 160 |
| 9 | Welk proces lekt geheugen | Op een server met alle rollen het proces aanwijzen, ook voor geheugen buiten de gewone tellers | nee | 80 tot 160 |
| 10 | Een websessie per gebruiker beëindigen | Privacy Guard | nee | 60 tot 120 |
| | **Samen** | | | **1.280 tot 2.340** |

**Het bewijs bij de vijf die niet in het document staan, in het kort:**

- **Neemt de camera echt op.** Bij een klant meldden 88 camera's dat ze waren ingesteld om op te nemen, terwijl 18 al 25 uur
  tot ruim 5 dagen niets hadden weggeschreven en 7 nooit iets. In oktober 2026 is hier een onderzoek naar gedaan met een
  koerswijziging; de kernvraag bleef open en het testplan is niet uitgevoerd. In de app ziet een klant daardoor nooit "Alles
  werkt": de server kan het niet bevestigen.
- **Uitlezen binnen grenzen.** Het uitlezen gaf bij een klant 180 aanmeldingen per uur op de Management Server en 300.000
  regels in het auditlog in vijf dagen. Over SSH kwamen er nul camera's terug. De eerste poging om opdrachten als "alleen
  lezen" in te delen, is na vijf beveiligingsrondes vervangen.
- **Een service die draait maar niets doet.** Bij een klant crashte de kentekenherkenning ongeveer één keer per dag en
  herstartte in drie seconden, zodat de service nooit gestopt leek.
- **Welk proces lekt geheugen.** Bij een klant groeide het geheugen ongeveer 6 GiB per uur; het zat afhankelijk van het
  aantal camera's in geheugen dat met de videokaart wordt gedeeld of in dat van het proces. Drie dagen zoeken, zes
  verworpen verklaringen, de oorzaak deels nog open.
- **Een websessie beëindigen.** De oplossing van juni 2026 is grof en voor één situatie gevonden.

## 1a. Hoe de tien zijn opgebouwd

Er zijn 52 technische punten nagelopen: 29 uit de code en de documentatie van Neryx (reeks K), 12 uit een kaart van alles
wat Neryx doet (reeks F), en 11 uit de Client Guardian en de combinatie met Neryx (reeks G). Veel daarvan bleken hetzelfde
probleem, net iets anders bekeken. Die zijn samengevoegd tot tien vraagstukken, omdat de handleiding één concreet probleem
per project wil (p. 7), elk probleem maar één keer mag tellen, en een vraagstuk met meerdere bewijzen en proeven eronder
sterker staat dan dertig losse punten die op elkaar lijken.

De nummers verwijzen naar de bestanden in de dzt-roadmap (`wbso/knelpunten/` en `wbso/beoordeling-knelpunten.md`).

| | Vraagstuk | Opgebouwd uit | Wat het ondersteunt (bewijs en testgevallen) |
|---|---|---|---|
| 1 | Een toestand die aantoonbaar klopt (K-1) | Gebeurtenissen niet missen; hetzelfde gedrag op elke XProtect-versie (K-2); geen verlies tussen agent en server (K-3); metingen die te laat of in de verkeerde volgorde aankomen (K-21); de werkplek als tweede waarnemer (G-4); de klok van de werkplek (G-10) | Peilen mist korte storingen (K-22); twee meldingspaden die dezelfde storing verschillend beoordelen (F-2); metingen die van de taal van Windows afhangen (F-1) |
| 2 | Bevroren beeld (K-4) | De meting aan de serverkant; ziet de operator een lopend beeld (G-1, het werkplekdeel van K-27); bevroren of alleen stil (G-2) | Een overbelaste pc (G-3) |
| 3 | Herstel dat veilig is en werkt (K-5) | Vooraf: wat raakt een actie (K-29); halverwege: een actie die blijft hangen (K-6); achteraf: was de actie de oorzaak; alle herstelacties (uit F-5) | Meerdere partijen die tegelijk ingrijpen (K-7, G-9); een nameting die niets bewijst (uit F-3); firmware die direct wordt bevestigd (F-6); wachtwoorden terugschrijven (uit F-5) |
| 4 | Privacyzones op tijdschema (K-28) | Staat op zichzelf | De waarschuwing van Milestone tegen vaak wijzigen |
| 5 | Waar zit de storing en waardoor (K-19) | In welke laag (K-19); de oorzaak uit de logs (K-17); regels die uit één klant komen (F-4); de keten tot het scherm (G-6) | Offline of de route kwijt (uit K-10); haperend beeld (G-3) |
| 6 | Neemt de camera echt op (K-13) | Wat moet een camera opnemen en doet hij dat; het meten van de bewaartermijn (uit K-25); de herkenning van opnameregels (F-8) | Het onderzoek en de metingen van oktober 2026 |
| 7 | Uitlezen binnen grenzen (K-14) | De Management Server en de database niet belasten (K-14); meten op een overbelaste recorder (K-26); veilig uitlezen zonder agent op de recorder (K-24); de modus naast de recorder (F-11); de shell op afstand (F-9); meedraaien in het programma van de operator (G-5) | De klacht van een klant over de belasting |
| 8 | Een service die draait maar niets doet (K-20) | Staat op zichzelf | Levert de meting voor de nameting van vraagstuk 3 |
| 9 | Welk proces lekt geheugen (K-16) | Staat op zichzelf | Het veldgeval van 2026 |
| 10 | Een websessie per gebruiker beëindigen (K-18) | Staat op zichzelf | — |

**Wat buiten de tien viel:** drie twijfelgevallen (§2) en 23 punten gewoon ontwikkelwerk (§3). Van de 52 punten is er geen
weggegooid: elk staat in de roadmap met het oordeel erbij.

## 2. Drie twijfelgevallen

| Vraagstuk | Waarom twijfel | Wie beoordeelt |
|---|---|---|
| Twee camerastromen als één (T4) | Nu niet te onderbouwen: het haalbaarheidsrapport is niet gezien, het staat in 2028, en het is niet het werk van Losseny | Dennie |
| De box die de opname overneemt (T4) | Milestone biedt het meeste al als standaard (failover per camera in Expert en Corporate; ophalen uit de camera vanaf Professional+). Het wordt wel gebouwd | Dennie (welke weg) |
| Pseudonimiseren vóór de AI-analyse | In de kern patroonherkenning | voorleggen aan SubVice |

## 3. Wat gewoon ontwikkelwerk is

T5 en T6 (opslaan en doorsturen, de QR-code, de box als tijdbron, certificaten uitrollen); afspreken welke watchdog mag
herstellen; de stroominterface en de melding aan de monteur uit T7; een aanpak per cameramerk; de integrator; firmware; de
agent die zichzelf bijwerkt; overal "onbekend" tonen waar niet gemeten is; het samenvoegen van de twee meldingspaden die nu
naast elkaar lopen.

Samen 23 punten, in een eerste raming 604 tot 1.312 uur. Het bouwen rond de tien vraagstukken komt daar bovenop: 572 tot
1.104 uur. Het platform zelf (de schermen, de apps) is niet geraamd.

## 4. De uren naast de planning in het document

Eén persoon heeft bij 46 werkweken ongeveer 1.100 uur per jaar bij 24 uur per week, en 1.840 bij 40 uur.

| Wat in het document in 2027 staat | Onderzoek en bouwen (uur, raming) |
|---|---|
| T1, het hele jaar | 240 tot 420 |
| T3, het hele jaar | 220 tot 420 |
| T8, drie van de vier kwartalen | 120 tot 240 |
| T2, vanaf het derde kwartaal: de helft | 150 tot 260 |
| De testopstelling | 60 tot 120 |
| **Samen in 2027** | **790 tot 1.460** |

Daarvan is ongeveer twee derde onderzoek. De planning over drie jaar in het document is dus haalbaar voor één persoon die
er het grootste deel van de week aan werkt. Alles in 2027, zoals in de interne versie, past niet: alle tien vraagstukken
met het gewone werk zijn samen 2.554 tot 4.960 uur.

**Waar de raming op steunt:** de planning die Amine in oktober 2026 maakte voor vergelijkbaar werk aan dezelfde code
(kleine taken 4 tot 8 uur, middelgrote 12 tot 16, grote 28 tot 40). Die planning werd niet gehaald; de lage kant is
ongeveer zijn maat, de hoge kant het dubbele. Onderzoek is slecht te ramen: de bandbreedtes zijn breed.

## 5. Wat de vijf gedeelde vraagstukken scherper maakt

| | Wat erbij moet |
|---|---|
| T1 | Milestone hervat zelf binnen 30 seconden (vanaf 2023 R3): dat is uitgangssituatie. In Neryx lopen nu twee meldingspaden naast elkaar die dezelfde storing verschillend beoordelen: er is niet één toestand |
| T2 | Het deel vóór de actie (wat raakt ze). Geen enkele actie die iets wijzigt, is ooit tegen een echt systeem getest. Kiezen per klant en uitrollen horen buiten het vraagstuk |
| T3 | Twee helften: de server, en wat de operator ziet. De meting op de werkplek ziet nu wat is aangeleverd, niet wat is getekend, en kan een camera die alleen bij beweging stuurt niet van een bevroren camera onderscheiden |
| T7 | De keten doorlopen tot het scherm; de logs erbij. De regels waarmee Neryx storingen herkent, komen nu bijna allemaal uit één incident bij één klant |
| T8 | De waarschuwing van Milestone tegen vaak wijzigen voorop; de lus en de hashketen zijn bekende technieken |

## 6. Wat er geldt voor alles hierboven

- De code is gelezen, niet getest op een echt systeem. Geen enkele automatische test draait tegen een echte XProtect.
- De uitspraken over Milestone komen uit hun documentatie en forum, niet uit een test.
- Wat er in 2026 is onderzocht en gebouwd, is uitgangssituatie en telt niet mee.
- Voor de WBSO telt alleen onderzoek dat een medewerker in dienst zelf doet; code die met een AI is gegenereerd, is op zich
  geen S&O.

## 7. Waar dit staat in de dzt-roadmap

Haal `main` binnen (`git pull origin main`).

| Wat je wilt weten | Waar |
|---|---|
| De tien, de twijfelgevallen en het gewone werk in één tabel | `wbso/beoordeling-knelpunten.md`, "Eindstand na de aanscherpingen" |
| Per vraagstuk: het probleem, wat er in de code staat, de toets aan de regels, de proef | `wbso/knelpunten/K-01…` tot en met `K-29…` |
| Hoe de punten uit de functiekaart (F) en de Client Guardian (G) zijn beoordeeld | `wbso/beoordeling-knelpunten.md`, "Reeks F" en "Reeks G" |
| Alles wat Neryx doet, per functie | `internal/neryx-functiekaart.md` |
| De Client Guardian en de combinatie met Neryx | `internal/client-guardian-functiekaart.md` |
| De app voor klanten en operators | `internal/neryx-guardian.md` |
| Het werk als lijst, ook wat geen WBSO is | `internal/neryx-technisch-werk.md` |
| De uren en waar ze op steunen | `internal/neryx-urenraming.md` |
| De fouten en risico's (CC-1 tot en met CC-35) | `internal/neryx-v1-technische-problemen.md` |
| De regels van de WBSO, met paginanummers | `wbso/00-spelregels.md` |
| Wat de documentatie van Milestone zegt | `bronnen/2026-12-05-milestone-…` (drie bestanden) |

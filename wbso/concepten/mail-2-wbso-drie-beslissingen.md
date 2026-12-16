# Mail 2 van 3 (concept): de WBSO, drie dingen om samen te beslissen

- **Wat het is:** een concept voor de mail aan Dennie over de WBSO-aanvraag: wat mijn controle heeft opgeleverd, en drie
  beslissingen die we samen moeten nemen voordat het naar SubVice gaat. ~~**Niet verstuurd.**~~ **Verstuurd op 6 december 2026** aan Dennie, vanuit het Gmail-concept, door Claude op verzoek
  van Losseny (*"alle mails kan je versturen"*). Geschreven door Claude in de
  naam van Losseny, op 5 december 2026.
- **Aanleiding:** Losseny, 5 december 2026: *"dit zijn vragen die naar dennie moet. Met verduidelijking naar dennie over dat
  ik niet weet hoe hard zij gaan controleren, dus daar moeten we goed over nadenken voordat we iets besuiten"*.
- **Bijlage:** `bijlage-vraagstukken.md` (het overzicht van de tien vraagstukken, de twijfelgevallen en de uren).
- **Bijgewerkt na de antwoorden van Losseny** (5 december 2026): de volgorde van de zes punten is akkoord (*"de volgorde is
  oke"*); bij de Client Guardian staat nu dat Losseny het werk overneemt (*"ik ben de gene die het werk over neemt"*); de twee
  omschrijvingen van Privacy Guard staan in de mail; de vraag over de Server Guardian is uitgeschreven.
- **Aangevuld later op 5 december 2026** (op verzoek van Losseny): hoe de tien vraagstukken zijn opgebouwd uit de losse
  technische problemen, en een stuk over het binnenhalen van de dzt-roadmap en wat Dennie kan bekijken als hij tijd
  heeft. **Let op: eerst zelf `git push origin main` doen**; de lokale `main` staat 16 commits voor, en zonder die push
  ziet Dennie niets van het werk van 5 december.
- **Waar het op steunt:** `~/Projects/roadmap/wbso/beoordeling-knelpunten.md` (jouw oordelen van 5 december 2026),
  `internal/neryx-urenraming.md` (raming van Claude, niet door jou nagekeken) en `wbso/00-spelregels.md` (de regels, met
  paginanummers van de Handleiding WBSO 2027).
- **Ingevuld op 6 december 2026** (voorstel van Claude, overgenomen door Losseny: *"ja neem alle drie over"*): het voorstel
  voor 2027 (T1, T2, T3, T8 en twee vraagstukken erbij). Er staan geen invulplekken meer in deze mail.
- **Hersteld op 6 december 2026** (Claude): het stuk "De roadmap binnenhalen, en wat je kunt bekijken als je tijd hebt" was
  op 5 december 2026 door een fout in een script van Claude uit de mail verdwenen (bij het bijwerken van de regel over de
  Client Guardian). Teruggezet uit het script waarmee het was gemaakt, met de wijzigingen bij punt 1, 2 en 3 die Losseny
  daarna had goedgekeurd. **Lees dit stuk na.** In de mail staat "Ik heb het vandaag gepusht": dat klopt pas na
  `git push origin main` (op 6 december 2026 stond `main` nog 1 commit voor).
- **Vóór het versturen zelf doen:**
  1. ~~De plekken met **[INVULLEN]** invullen.~~ Gedaan op 6 december 2026.
  2. **De uren zijn een raming van Claude.** Zet er je eigen getallen in, of zeg erbij dat het een eerste raming is. Het
     voorstel voor de zes vraagstukken in 2027 is ook van Claude en niet door jou besloten.
  3. De regels over de WBSO zijn nagelezen in de handleiding; hoe RVO in de praktijk controleert, weet Claude niet. Dat
     staat ook zo in de mail.
  4. Termijn van Dennie: woensdag 9 december 2026.
- **Aangepast op 6 december 2026** (Losseny: *"dennie is vanaf vandaag op zakenreis dus als we iets met hem doornemen of hij
  zelf dingen moet doornemen of bevesten zal het waarschijlijk zijn wanneer hij tijd heeft of wanneer hij terug is"*;
  Claude schreef de zinnen, voorstel, door Losseny na te lezen): het slot vraagt niet meer om "deze week" maar om een moment wanneer Dennie tijd heeft, met de
  uiterste datum erbij; "vandaag gepusht" is "gepusht" (gepusht door Losseny op 6 december 2026, `28f75dd`); de draft-PR's
  "maandag 7 december".

- **Slot gewijzigd op 6 december 2026** (Losseny: *"is beter als je dit doet: Zullen we dit deze week doornemen, wanneer je
  tijd hebt?"*): het slot is weer de oorspronkelijke alinea, met deze zin. De zinnen van Claude over de reis ("Ik weet dat je
  op reis bent", "Bellen kan ook", "kunnen wachten tot je terug bent") zijn eruit. "Deze week" is de week van 7 december 2026.

---

**Aan:** Dennie
**Onderwerp:** WBSO en de Neryx-roadmap: drie dingen om samen te beslissen

Hoi Dennie,

Ik heb beide versies van de roadmap gelezen en alles wat ik aan technische knelpunten kon vinden, één voor één langs de
regels van de WBSO gelegd: in de code van Neryx, de Client Guardian en de app, en in de plannen van Amine van oktober. De
antwoorden op je elf vragen stuur ik apart. Deze mail gaat over drie dingen die we volgens mij samen moeten beslissen
voordat er iets naar Thomas gaat.

Eerst de uitkomst in het kort. Het overzicht staat in de bijlage.

- Ik kom op **tien vraagstukken die ik kan verdedigen**. Jouw document heeft er acht.
- **Vijf zitten in allebei:** T1, T2, T3, T7 en T8.
- **Drie van de jouwe zie ik anders:** T5 en T6 lijken mij gewoon ontwikkelwerk (opslaan en doorsturen, de box als tijdbron,
  certificaten uitrollen zijn bekende technieken), en T4 kan ik nu niet onderbouwen: ik heb het haalbaarheidsrapport niet
  gezien, en Milestone biedt voor de box meer dan ik dacht.
- **Vijf van de mijne staan niet in jouw document:** een camera die "Recording" meldt maar niet opneemt; Milestone uitlezen
  zonder de klant te belasten; een service die "Running" meldt maar niets doet; vaststellen welk proces geheugen lekt; en
  een websessie per gebruiker beëindigen. De eerste heeft van alles het sterkste bewijs.

## Hoe de tien zijn opgebouwd

Ik ben niet met tien begonnen. Ik heb 52 technische punten nagelopen: 29 uit de code en de documentatie van Neryx, 12 uit
een kaart van alles wat Neryx doet, en 11 uit de Client Guardian en de combinatie met Neryx. Veel daarvan bleken hetzelfde
probleem te zijn, net iets anders bekeken. Een paar voorbeelden:

- "Gebeurtenissen niet missen", "hetzelfde gedrag op elke XProtect-versie", "geen verlies tussen agent en server" en
  "metingen die te laat binnenkomen" zijn vier kanten van één vraag: klopt de toestand aantoonbaar?
- "Een actie die halverwege blijft hangen", "wat raakt een actie vooraf" en "heeft de actie geholpen" zijn één vraag over
  herstel: vooraf, halverwege en achteraf.
- "In welke laag zit de storing" en "de oorzaak uit de logs halen" zijn één afleiding: waar en waardoor.

Die heb ik samengevoegd. Dat is een bewuste keuze, om twee redenen. De handleiding wil één concreet probleem per project en
geen opsomming (p. 7), en elk probleem mag maar één keer tellen. En tien vraagstukken die elk meerdere bewijzen en proeven
onder zich hebben, zijn sterker dan dertig losse punten die op elkaar lijken: een beoordelaar die er één afwijst, wijst
dan niet meteen de rest af.

Wat overbleef: tien vraagstukken, drie twijfelgevallen, en 23 punten gewoon ontwikkelwerk. In de bijlage staat per
vraagstuk waaruit het is opgebouwd.

## 1. Welke vraagstukken gaan in de aanvraag voor 2027?

Tien is te veel voor één jaar. Ik heb een eerste raming gemaakt van de uren (zie de bijlage): alleen het onderzoek aan de
tien is 1.280 tot 2.340 uur. Eén persoon heeft bij 24 uur per week ongeveer 1.100 uur per jaar.

De vier die in jouw document al in 2027 staan (T1, T3, T8 en het begin van T2), kom ik op 790 tot 1.460 uur. Dat is
haalbaar voor één persoon die er het grootste deel van de week aan werkt, en krap aan de hoge kant.

Mijn voorstel voor 2027: T1, T2, T3 en T8, plus "neemt de camera echt op" en "service draait maar doet niets". Die laatste
twee horen erbij omdat de nameting van T2 ze nodig heeft: je kunt niet vaststellen dat een herstel heeft geholpen als je
niet kunt meten of de camera opneemt en of de service iets doet.

## 2. Eén planning, en uren die we kunnen waarmaken

Dit is het punt waar ik het meest over wil nadenken voordat we iets vastleggen.

Er zijn nu twee planningen: naar SubVice gaat drie jaar, intern staat alles in 2027. En de uren staan nog open. Wat ik in
de handleiding lees:

- Een aanvraag bevat het werk van dat jaar, en wat we uitvoeren moet overeenkomen met wat is goedgekeurd (p. 12, 18, 41).
- Vanaf 1 januari moeten we per project bijhouden welke uren we maken (p. 17-18), en in 2028 melden we de werkelijke uren
  (p. 21).
- Uren aan iets wat niet is aangevraagd, tellen niet. Uren die zijn aangevraagd en niet gemaakt, moeten we terugmelden.

**Ik weet niet hoe streng RVO in de praktijk controleert.** Juist daarom wil ik dat we hier goed over nadenken voordat we
iets besluiten wat ons later opbreekt. Als we vraagstukken aanvragen waar in 2027 geen onderzoek in gaat zitten, of uren
begroten die één persoon niet kan maken, dan staat dat op papier met onze naam eronder.

Wat ik voorstel:

- **Eén lijst.** Wat naar de WBSO gaat, is een deel van wat we in 2027 echt doen: dezelfde vraagstukken, met uren die we
  kunnen waarmaken. Intern mag het plan breder zijn; daar staat ook het gewone werk in.
- **Aan Thomas vragen hoe het werkt, voordat hij de aanvraag schrijft.** Drie vragen: hoe controleert RVO achteraf en wat
  willen ze dan zien; wat gebeurt er als we minder uren maken dan begroot; en kunnen we later in het jaar een vraagstuk
  toevoegen als blijkt dat we eraan toekomen?
- **Liever te weinig dan te veel begroten**, als het antwoord op de laatste vraag ja is.

Wat ik daarvoor van jou moet weten:

- Hoeveel uur per week heb ik in 2027 werkelijk voor Neryx, naast ISO 27001 en klantwerk?
- Werkt er iemand naast mij aan mee die in dienst is? Uren van stagiairs tellen niet.
- Zijn we starter, en is er eerder WBSO aangevraagd?

## 3. De tekst van de vijf vraagstukken die we delen

Voor T1, T2, T3, T7 en T8 zijn er nu twee omschrijvingen: die in jouw document, en een die ik heb aangescherpt met wat ik
in de code en in de documentatie van Milestone vond. RVO beoordeelt de tekst, dus het doet ertoe welke we insturen. Twee
voorbeelden:

| | In het document | Wat ik vond |
|---|---|---|
| T1 | De stroom van Milestone garandeert na een herverbinding niet dat er niets ontbreekt | Vanaf XProtect 2023 R3 hervat Milestone zelf, als dat binnen 30 seconden gebeurt. Het knelpunt is wat er bij een langere onderbreking gebeurt: dan is er geen melding van wat er gemist is |
| T8 | Nieuw is een lus die de bedoelde stand gelijktrekt, en een journaal met een hashketen | Dat zijn bekende technieken. Wat wel sterk is: de documentatie van Milestone waarschuwt dat het systeem overbelast kan raken als je maskers vaak wijzigt, en dat is precies wat PGZ doet |

Bij T1 beweert de tekst nu iets wat Milestone deels al oplost. Bij T8 staan als "nieuw" de onderdelen die niet tellen.

Mijn voorstel: **jouw opbouw, met de aangescherpte inhoud.** De opbouw van het document is goed (probleemstelling,
knelpunten, wat er nieuw is, testaanpak); ik lever per vraagstuk de tekst aan. De uitspraken over Milestone komen uit hun
documentatie, niet uit een test; die moeten we nalezen voordat ze in de aanvraag staan.

## Nog twee dingen

- **T4:** wil jij beoordelen of dit meegaat? En waar staat het haalbaarheidsrapport?
- **De Client Guardian:** vier van de tien vraagstukken hebben ook een kant op de werkplek (bijvoorbeeld: ziet de operator
  een lopend beeld). Ik neem dat werk over, dus die kant kan mee in de aanvraag als wij dat willen.

## De roadmap binnenhalen, en wat je kunt bekijken als je tijd hebt

Alles hierachter staat in de dzt-roadmap. Ik heb het gepusht; haal `main` binnen (`git pull origin main`), dan
heb je het lokaal.

**Als je tien minuten hebt:**

- `wbso/beoordeling-knelpunten.md`, de sectie "Eindstand na de aanscherpingen": de tien, de twijfelgevallen en het gewone
  werk in één tabel.

**Als je een uur hebt:**

- `wbso/knelpunten/`: één bestand per knelpunt, met het probleem, wat ik in de code zag, de toets aan de WBSO-regels, en
  de proef die ik voor me zie. Begin bij de vijf die niet in jouw document staan: K-13, K-14, K-16, K-18 en K-20.
- `internal/neryx-functiekaart.md`: alles wat Neryx doet, per functie, met of het aan staat en waar "werkt" eigenlijk
  "werkte in één situatie" betekent.
- `internal/neryx-urenraming.md`: waar de uren vandaan komen.

**Wat ik jou wil vragen te onderzoeken, omdat jij het beter weet dan ik:**

1. **De Client Guardian** (`internal/client-guardian-functiekaart.md`). De plugin meet wat de Smart Client aangeleverd
   krijgt, niet wat er op het scherm staat, en kan een camera die alleen bij beweging stuurt niet van een bevroren camera
   onderscheiden. Klopt dat met wat jij weet? Ik neem het werk hieraan over, dus ik wil weten wat jij erover weet dat niet
   in de code staat.
2. **Privacy Guard.** Twee van de tien vraagstukken gaan daarover. Dat is het deel dat ik het minst ken. Kloppen deze twee
   omschrijvingen?
   - *Een websessie beëindigen:* bij een alarm moet Privacy Guard de toegang tot camerabeeld intrekken. Een gebruiker
     blokkeren of zijn rol afnemen haalt een lopende sessie in de webbrowser niet weg, en de Mobile Server geeft geen
     koppeling tussen sessie en gebruiker. Het vraagstuk: de sessie van precies één gebruiker beëindigen, zonder de
     anderen te raken. Wat er nu draait, haalt alle verbindingen op de poort weg.
   - *Privacyzones op tijdschema:* aantonen dat beeldzones op de server op tijdschema afgedekt en weer vrijgegeven kunnen
     worden op een systeem dat niet voor vaak wisselen van privacymaskers is gemaakt: zonder overbelasting, zonder gat in
     de opname, en met een aantoonbaar juiste stand per zone.
3. **De Server Guardian.** Jouw toolkit heb ik alleen via de documentatie en je mail van 2 december gezien, niet de code
   zelf. Drie vraagstukken raken eraan: welk proces lekt geheugen (de toolkit heeft een regel die de Recording Server niet
   automatisch de schuld geeft), een service die draait maar niets doet (de toolkit start gestopte services weer op), en
   wie er mag herstellen. Mijn vraag: wat meet of doet de toolkit op deze drie punten al, dat ik als uitgangssituatie moet
   opschrijven? De twee draft-PR's lees ik maandag 7 december.
4. **T4.** Het haalbaarheidsrapport, en de keuze voor de box: de failover van Milestone, opslag in de camera, of zelf
   opnemen. Wat Milestone als standaard biedt, staat in `bronnen/2026-12-05-milestone-failover-en-edge-storage.md`.
5. **Drie ideeën waar ik geen oordeel over heb** (`internal/neryx-technisch-werk.md` §12): weet Neryx of een camera bewust
   uit staat; is het beeld bruikbaar en niet alleen aanwezig; en is het bewijs compleet over de hele bewaartermijn. WBSO,
   of gewoon werk?
6. **Welke versies en edities van XProtect** er bij onze klanten draaien. Dat bepaalt bij T1 en T4 wat er speelt.

Zullen we dit deze week doornemen, wanneer je tijd hebt? Dan kan het daarna met de juiste vragen naar Thomas. De deadline van
20 december is een zondag, dus praktisch is vrijdag 18 december de laatste dag.

Groet,
Losseny

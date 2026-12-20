# Eigen taken rond Neryx

- **Wat het is:** taken van Losseny rond Neryx die geen klantwerk zijn en niet in de DZT-roadmap horen (besluit van
  Losseny, 4 december 2026: eigen taken staan in `dzt-personal`, niet in de roadmap). Taken voor klanten staan in
  `../acties-klanten.md`.
- **Aangemaakt:** 5 december 2026, door Claude, op verzoek van Losseny (*"belangrijk dat we hier een taak van maken om zijn
  vraag te beantwoorden in dzt personal"*).

## Open

### 1. De vraag van Dennie over integrators beantwoorden (vraag 7)

- **Van wie:** Dennie, mail van vrijdag 4 december 2026, 14:17 ("Neryx-roadmap definitief: technische check vóór SubVice"),
  vraag 7: *"Hoe groot is de stap van single-tenant naar multi-tenant met org_id? En kunnen integrators dezelfde TOTP-login
  gebruiken als de operator-app?"*
- **Uiterlijk:** woensdag 9 december 2026 (de termijn van Dennie voor de hele reactie).
- **Stand 6 december 2026:** beantwoord in mail 3 (`../wbso/mail-3-antwoorden-op-je-vragen.md`, vraag 7), verstuurd aan Dennie
  op 6 december 2026. Raming 80 tot 160 uur (raming van Claude, overgenomen door Losseny). Open: het antwoord van Dennie op
  de wedervraag wat een integrator moet kunnen (alleen meekijken, of ook ingrijpen). Dennie is op zakenreis.
- **Waarom het een eigen taak is:** bij het bespreken van de functiekaart (punt F-10, 5 december 2026) oordeelde Losseny
  "gewoon werk" voor de WBSO, maar wel belangrijk genoeg om er een taak van te maken. Een integrator is een
  installatiebedrijf dat Neryx zou afnemen voor zijn eigen klanten; nu gebruikt alleen DZT het.
- **Waar het antwoord komt:** in `../wbso/concept-reactie-dennie-roadmap-v2.md`, deel 3, vraag 7. Daar staat nog één
  invulplek: de inschatting van de omvang.

**Wat er al uit de code bekend is** (neryx `c4df0cb`; uitwerking in
`~/Projects/roadmap/internal/neryx-functiekaart.md` §4.4; niets getest, wat in de productiedatabase staat is niet gezien):

| Wat er is | Wat ontbreekt |
|---|---|
| De rol "integrator" bestaat | Een integrator kan niet inloggen: de rol staat op geen van de twee inlogoppervlakken (`server/auth/surfaces.py:4-7`) |
| Organisaties van de soort "integrator", met klanten eraan gekoppeld, bestaan in de database | Ze zijn niet aan te maken of te koppelen via de API (`server/routers/organizations.py` kent geen "kind" en geen "integrator_id"); alleen rechtstreeks in de database |
| Afscherming per organisatie werkt en sluit bij twijfel | Instellingen, AI en playbooks gelden voor de hele vloot, niet per organisatie |
| Een integrator heeft een maandquotum voor "waarom"-vragen en kan een geval aan DZT overdragen | De rol kan niets met toegang op afstand, RDP of automatisering |
| | De tweede factor (TOTP) geldt alleen voor admin en technicus, op het publieke operatoradres |
| | Een integrator die de lijst van goedkeuringen opvraagt, krijgt een fout (afgeleid door een lezer, niet nagelezen) |

**Wat ik zelf nog moet doen:**

- [ ] De omvang inschatten. Onderdelen om te schatten: (1) inloggen voor integrators, met tweede factor; (2) organisaties
      aanmaken en klanten koppelen in het beheer; (3) instellingen per organisatie in plaats van voor de hele vloot;
      (4) bepalen wat een integrator mag met toegang op afstand en goedkeuringen; (5) schermen voor de integrator (de
      operator-app staat in een andere repo en is niet bekeken).
- [ ] Het antwoord op het tweede deel formuleren: dezelfde TOTP-login als de operator-app kan nu niet; wat is ervoor nodig.
- [ ] De invulplek bij vraag 7 in de conceptreactie invullen.
- [ ] Navragen bij Dennie wat een integrator moet kunnen (alleen meekijken, of ook ingrijpen); dat bepaalt de omvang.

### 2. Nakijken of de back-up van Neryx loopt, en wie hem kan teruglezen

- **Waarom:** bij het bespreken van de functiekaart (punt F-12, 5 december 2026) oordeelde Losseny "gewoon werk" voor de
  WBSO, en vroeg hij dit als taak hier te zetten. Het is het dringendste punt van de reeks: als de back-up niet loopt en de
  server uitvalt, zijn de gegevens van alle klanten weg.
- **Uiterlijk:** de week van 7 december 2026 (voorstel van Claude, overgenomen door Losseny op 6 december 2026).
- **In het portaal** (aangemaakt door Claude op 6 december 2026, op verzoek van Losseny: *"maak ook taken voor dinsdag"*;
  project "DZT Intern - Neryx"; ~~deadline dinsdag 8 december 2026~~ zonder deadline, weggehaald op 6 december 2026 op
  verzoek van Losseny, die met "dinsdag" het gedane werk van dinsdag 1 december bedoelde): PRO-1456 (deze taak, de back-up), PRO-1457 (punten 2 en
  3 uit mail 1 naspelen), PRO-1458 (playbooks in de productiedatabase) en PRO-1459 (ONVIF-herstart per merk).
- **Wat er uit de code en de documentatie bekend is** (neryx `c4df0cb`; uitwerking in
  `~/Projects/roadmap/internal/neryx-functiekaart.md` §6; **niets is op de server zelf nagekeken**):
  - Er is een back-up gebouwd: elke nacht om 03:10 een dump van de database, versleuteld, naar opslag buiten de deur,
    8 dagen bewaard (`infra/backup/` in neryx).
  - De README van neryx zegt dat het toegangsbewijs voor die opslag "Nog aan te maken" is (regel 86, zelf nagelezen
    door Claude). Dan loopt de back-up *waarschijnlijk* niet.
  - De README van de back-up zegt: "No alert when the backup fails or goes stale" (regel 27, zelf nagelezen).
  - Volgens de README staat de sleutel om een back-up terug te lezen alleen op de Mac van Amine (gelezen door een lezer,
    niet zelf nagelezen). Amine is sinds 30 november 2026 weg.
  - De tien achtergrondtaken van de server draaien zonder toezicht (CC-32 in de roadmap).

- **Stand 9 december 2026** [gecontroleerd op de server]: de nachtelijke back-up naar R2 **heeft nooit gedraaid** (geen
  timer, geen token). Een handmatige back-up van 9 december 2026 staat versleuteld op de Mac van Losseny en is **met succes
  hersteld** op een testcontainer. Alles in [2026-12-09-back-up-controle.md](2026-12-09-back-up-controle.md).

**Wat ik zelf moet doen:**

- [x] Op de productieserver nakijken of de back-up loopt: gedaan op 9 december 2026; hij loopt niet.
- [ ] Navragen bij Dennie of het toegangsbewijs voor de opslag is aangemaakt (volgens de README ligt dat bij hem). Op
      9 december 2026 nagekeken: er staat geen `r2.env` op de server.
- [x] ~~Navragen bij Amine of Dennie waar de sleutel staat om een back-up terug te lezen~~: hij staat op de Mac van Losseny
      (`~/.config/neryx-backup.key`); het herstel van 9 december 2026 is ermee gelukt. Nog open: een tweede kopie in de
      kluis.
- [x] Eén keer proberen een back-up terug te lezen op een testmachine: gelukt op 9 december 2026 (0 fouten, 66 tabellen).
- [ ] Daarna, als werk aan Neryx: een waarschuwing als de back-up mislukt of te oud is, en toezicht op de achtergrondtaken.

### 3. De twee draft-PR's van de Server Guardian lezen

- **Wanneer:** maandag 7 december 2026, samen met het werk voor Sherpa (Losseny, 6 december 2026: *"ik pak het maandag op en
  niet na maandag"*; eerder: Losseny, 6 december 2026: *"pas morgen aan naar na maandag samen
  met sherpa"*). ~~Zondag 6 december 2026 (Losseny, 5 december 2026: *"zet dat ik de draft morgen oppak"*).~~
- **Wat:** `milestone-toolkit` #1 (Guardian 4.4.0 / toolkit 2.4.0) en `neryx` #2 (Neryx leest de Guardian uit); mail van Dennie
  van 2 december 2026, 14:23. Volgens die mail: beide draft, de test van de toolkit 30 van 30, de tests van Neryx nog niet
  gedraaid, niet getest op een echte Windows-server als SYSTEM.
- **Waar op letten:** de beveiligingsfix (scripts die alleen door beheerders te wijzigen zijn); "één hersteller per service";
  wat de Guardian al meet voor de drie vraagstukken die eraan raken (geheugen, een service die draait maar niets doet, wie
  mag herstellen).
- **Nodig:** toegang tot GitHub in de terminal (`gh auth login`); in de sessie van 5 december 2026 kon Claude de PR's niet
  inzien.
- **Daarna:** Dennie laten weten wat je ervan vindt (staat zo in mail 3, vraag 9).

### 4. Wat Dennie vraagt in zijn reacties van zondag 6 december 2026

- **Bron:** twee mails van Dennie van 6 december 2026: 08:42 (antwoord op "Neryx: zeven dingen die mogelijk fout gaan") en
  10:23 (antwoord op "WBSO en de Neryx-roadmap: drie dingen om samen te beslissen"). Gelezen door Claude op verzoek van
  Losseny; hier alleen de taken, de inhoud komt in de roadmap zodra de branch van Dennie is opgehaald.
- **Uiterste datum voor de WBSO:** vrijdag 18 december 2026 (Dennie, 6 december 2026).

**Voor de WBSO:**

- [ ] Thomas van SubVice mailen met de vragen, met Dennie in cc (de drie vragen uit mail 2: hoe controleert RVO achteraf,
      wat als we minder uren maken dan begroot, kan er later een vraagstuk bij).
- [ ] De branch `verwerking-dennie-6dec` in dzt-roadmap samenvoegen (bron B44 en hoofdstuk 12 van het overleg). Eerst
      ophalen: `git fetch origin`; Claude kon dat op 6 december 2026 niet (geen toegang tot GitHub in de sessie).
- [ ] De twee nieuwe PDF's nalezen (WBSO 2027 en intern; links in de mail), vooral de tekst van T4 en T5 en het stuk over
      de box.

**Voor de back-up** (hoort bij taak 2 en bij PRO-1405 en PRO-1456 in het portaal):

- [x] Vaststellen of de back-up de afgelopen dagen liep: **nee**, hij heeft nooit gedraaid (geen timer, geen token op de
      server; nagekeken op 9 december 2026). ~~Hing het token aan het account van Amine, dan kan de back-up sinds
      1 december 2026 stilliggen~~ (vervallen op 9 december 2026, Claude: er was nooit een token).
- [ ] Het Cloudflare-account van Amine overzetten naar DZT en de back-up daarin meenemen (token op naam van DZT).
- [ ] Bij Jona navragen of de sleutel in de DZT-vault van 1Password staat, en of de restore van 25 november 2026 met Amine
      is gelukt. (De README van neryx noemt Bitwarden; Dennie noemt 1Password.)
- [x] Eén echte restore op een losse machine, niet op prod: gelukt op 9 december 2026, op de Mac van Losseny.
- [ ] Een melding als de back-up mislukt, naar support@.
- [x] Meten hoeveel ruimte de schijf van de database nog heeft: 82% vol, 11 GB vrij op 9 december 2026; ongeveer 34 GB
      Docker-cache is op te ruimen. Wanneer de schijf vol is: nog niet berekend.

**Voor de andere punten uit mail 1:**

- [ ] Punt 2 en 3 naspelen op de testopstelling (PRO-1457); kijken of het overlapt met DZT-30 en daar afvinken wat gedaan is.
- [ ] Punt 4: nakijken hoe de shell op afstand staat op de vijf actieve sites, en het aan Dennie melden **voordat** er iets
      bij een klant wordt gewijzigd.
- [ ] Punt 5, 6 en 7 als dev-item in het portaal zetten.

**Overig:**

- [ ] Meedoen aan de proefweek van het teambord in het portaal.
- [ ] De mail "Neryx Client Guardian 0.5.0: overzicht en voorstel om te testen" lezen (6 december 2026, 21:02, aan Losseny
      en Jona; niet geopend door Claude).

**Vervallen door zijn antwoord:** de raming voor integrators (taak 1: "we bouwen niets voor integrators"); de PGZ-spike zoals
beschreven in mail 3 (privacyzones gaan uit de WBSO, Mahir doet de proef); het nagaan van ONVIF als eerste route (PRO-1459:
Dennie wil eerst de PoE-poort, daarna per merk een eigen route).

### 5. ~~Dennie een bericht sturen met vijf punten voor de tekst van de versie voor SubVice~~

- **Vervallen op 9 december 2026** (vastgelegd door Claude, op verzoek van Losseny): Dennie legde de WBSO op 7 december
  2026 bij Losseny ("Pak jij de wbso maar op"). Losseny rondt de tekst nu zelf af; de vijf punten hoeven niet meer naar
  Dennie. Ze zijn verhuisd naar taak 6. De tabel hieronder blijft staan als naslag.

- **Wat:** een kort bericht (mail of app) aan Dennie met vijf dingen die in de versie voor SubVice aangepast moeten worden
  voordat het document naar Thomas gaat.
- **Waarom:** Dennie vroeg op 6 december 2026 de nieuwe PDF's na te lezen, "vooral de tekst van T4 en T5 en het stuk over
  de box". Claude las ze die dag en vond vijf punten; ze zijn nog niet aan Dennie doorgegeven. Uit deze tekst wordt de
  WBSO-aanvraag geschreven, dus wat erin staat, komt in de aanvraag. Taak gezet op verzoek van Losseny, 6 december 2026.
- **Uiterlijk:** vóórdat het document naar Thomas gaat. De aanvraag moet uiterlijk vrijdag 18 december 2026 de deur uit.
- **Om welk document het gaat:** "Neryx-Roadmap-WBSO 2027 (6 december 2026).pdf", de versie voor SubVice met vijf
  vraagstukken. De link staat in de mail van Dennie van 6 december 2026, 10:23. De tekst staat letterlijk in de roadmap:
  `~/Projects/roadmap/bronnen/2026-12-06-neryx-roadmap-wbso-2027-t1-t5.md` (bron B46). De bevindingen staan in
  `~/Projects/roadmap/internal/overleg-dennie-subvice.md` §14.1.
- **Let op de nummers:** in dit document is T4 "neemt de camera echt op" en T5 "een service die draait, werkt ook". In de
  oudere versies waren T4 en T5 de box en het werken aan boord.

**De vijf punten:**

| # | Waar in het document | Wat er staat | Waarom het anders moet | Wat ik voorstel |
|---|---|---|---|---|
| 1 | "Wie en hoeveel" | "Het werk wordt gedaan door medewerkers in dienst", en in de tabel daaronder Jona, die officieel nog stage loopt | De zin en de tabel spreken elkaar tegen. Uren van een stagiair tellen niet voor de WBSO | Jona pas noemen vanaf het moment dat hij in dienst is, of de zin aanpassen |
| 2 | T2 en T5, "Planning en wie" | "Losseny Diaby, vanaf Q2 met Jona" | Hetzelfde: zijn uren tellen pas na zijn stage | Erbij zetten: "zodra hij in dienst is" |
| 3 | T3, probleemstelling | Neryx moet een bevroren beeld onderscheiden van een geminimaliseerd venster, een offline camera en een overbelaste werkplek | Er ontbreekt één geval: een camera die alleen bij beweging beeld stuurt en dus terecht stilstaat | Dat geval toevoegen |
| 4 | T1, probleemstelling | "Voor herstel en overname is een realtime beeld nodig" | De overname door de box staat niet meer in deze aanvraag (gaat naar 2028) | "en overname" schrappen |
| 5 | De omslag | "Technische check: Losseny Diaby, 5 december 2026" | De tekst van T4 en T5 is na die datum geschreven en heb ik zelf nog niet gelezen | Eerst zelf T4 en T5 nalezen; daarna de datum van de check aanpassen |

**Eerst zelf doen, vóór het bericht:** T4 en T5 in het document lezen (punt 5). Mijn naam staat erop als technische check.
Kijk of de tekst klopt met wat ik weet; de vijf punten hierboven zijn van Claude en door mij nog niet nagegaan.

**Wat er verder klopte** (niet nodig in het bericht, wel goed om te weten): de vijf vraagstukken komen overeen met wat
Dennie besliste; de uitgangssituatie noemt alles een prototype; mijn aanpassingen uit de mail van 6 december zijn
verwerkt; de cijfers in T4 (88 camera's, 18 en 7) komen uit de code van neryx en niet uit de plannen van oktober, dus die
mogen naar buiten.

**Wat hiermee samenhangt:**

- De mail aan Thomas staat als concept in Gmail en wacht op de bevestiging van Dennie (gevraagd in mijn mail aan Dennie van
  6 december 2026). In die mail staat dat de roadmap "deze week" volgt.
- In dezelfde mail aan Dennie staat mijn zorg over doorbouwen op het prototype; daar is nog geen antwoord op.
- Punt 1 en 2 raken de vraag aan Thomas over de collega die stage loopt (vraag 4 in het concept).

### 6. De roadmap voor SubVice afmaken en naar Thomas sturen

- **Wat:** de Technology Roadmap voor 2027 (de versie voor SubVice, vijf vraagstukken) afmaken en naar Thomas Boerrigter
  van SubVice sturen, met Dennie in cc. Dit is de enige stap waar de WBSO-aanvraag nog op wacht.
- **Waarom bij mij:** Besluit (Dennie, mail van 7 december 2026, 06:12): "Pak jij de wbso maar op […] Alleen bij echte
  twijfels, vraag maar raak.. verder gewoon regelen." Ik antwoordde dezelfde dag dat ik de roadmap afrond en naar SubVice
  stuur.
- **Uiterlijk:** vrijdag 11 december 2026. In mijn mail aan Thomas van 7 december 2026 staat "deze week". Thomas schrijft
  daarna de aanvraag; die moet uiterlijk vrijdag 18 december 2026 de deur uit.
- **Waar alles staat:** de stand en de volgorde in `~/Projects/roadmap/internal/overleg-dennie-subvice.md` §15; de tekst
  van het document in `~/Projects/roadmap/bronnen/2026-12-06-neryx-roadmap-wbso-2027-t1-t5.md` (bron B46); de antwoorden
  van Thomas in `~/Projects/roadmap/bronnen/2026-12-09-mail-subvice-antwoorden-thomas.md` (bron B52).

**Stand 9 december 2026** (Claude, nadat Losseny vroeg wat de volgende stap was): de tekst is bijgewerkt en staat als
pagina klaar in [../../wbso/roadmap-wbso-2027/README.md](../../wbso/roadmap-wbso-2027/README.md), met de acht wijzigingen ten
opzichte van de versie van Dennie. Lokaal gemaakt met de huisstijl; niet via het portaal (dat weigerde het document, en
Losseny vroeg waarom het daar moest). De pdf is nog niet gemaakt: Chrome stopte met een fout in de sessie van Claude. De
eerste twee punten hieronder zijn daarmee gedaan door Claude en nog na te lezen door Losseny.

**Wat er moet gebeuren:**

- [ ] De tekst bijwerken met de vijf punten (de tabel bij taak 5): Jona niet als medewerker in dienst noemen (Thomas:
      stage-uren niet meenemen); bij bevroren beeld het geval toevoegen van een camera die alleen bij beweging beeld
      stuurt; "en overname" uit T1; de datum van de technische check.
- [x] ~~Eén zin toevoegen dat Neryx voor dit onderzoek opnieuw wordt opgezet met de kennis van het prototype (Besluit
      Dennie, 7 december 2026: "v2.0 moet vanaf scratch met de kennis van V1.0").~~ Vervallen op 10 december 2026 (besluit
      Losseny: "je hoeft nergens bij te zetten dat we de kennis gaan gebruiken van de prototype. we gaan het gewoon goed en
      beter onderzoeken, zoals de wbso van ons vraagt"); de zinnen zijn uit de tekst gehaald. De pdf moet opnieuw.
- [x] Zelf T4 ("neemt de camera echt op") en T5 ("een service die draait, werkt ook") nalezen; mijn naam staat erop als
      technische check. Gedaan op 10 december 2026; datum van de check op de omslag: 11 december 2026.
- [ ] Beslissen hoe het document wordt gemaakt: het bronbestand staat bij Dennie; Claude stelde op 9 december 2026 voor een
      nieuwe versie te maken via het portaal, in de huisstijl (voorstel, niet besloten).
- [x] Versturen aan Thomas, met Dennie in cc (Arjan Kroes stond ook in cc van de vorige mail). **Verstuurd op 10 december
      2026, rond 21:20**, als antwoord in de draad "Arjan / Dennie (+ Amine voor Dev) (Subsidie)" (Gmail-bericht
      `1a261a2678205506`), cc Dennie en Arjan Kroes, met de pdf van 21:12 als bijlage (`wbso/roadmap-wbso-2027/`, commit `870c8de`).

**Daarna:**

- [x] Feedback geven op het concept van SubVice. **Verstuurd op 16 december 2026, 13:23**
      ([mail](../../wbso/mail/2026-12-16-feedback-concept-wbso-aanvraag-aan-subvice.md)).
- [ ] De aangepaste versie van Thomas nalezen zodra die er is, vóór het indienen (SubVice wil uiterlijk 17 december 2026
      indienen; deadline 18 december 2026). Nagaan: 4 medewerkers, 1 S&O-medewerker, 920 uur, alle vijf de vraagstukken, het
      uurloon en de contactpersonen.
- [ ] Eind Q1 2027: contact met Thomas over uren voor Jona, zodra Jona in dienst is (advies Thomas, 11 december 2026).
- [x] ~~Met Thomas bepalen hoeveel uur er wordt begroot.~~ Besluit Losseny, 16 december 2026: 920 uur (20 uur per week), geen
      uren voor Mahir. Eerdere tekst: Thomas: minder maken dan begroot heeft geen gevolgen; later bijvragen
      kan, met meer controle. Ik heb bij 20 uur per week ongeveer 920 uur per jaar, en niet alles daarvan is onderzoek.
- [ ] Vóór 1 januari 2027: de urenadministratie (per dag, per project, per medewerker) en de projectadministratie
      (commits, testverslagen, ontwerpen) inrichten. Thomas helpt daar in januari mee. Het wordt één WBSO-project.

### 7. PoE-reboot van een camera via de switch: de gaten dichten (pilot Sea Huntress)

- **Van wie:** Dennie, mail van 10 december 2026, 14:14 ([mail](mail/2026-12-10-poe-reboot-camera-pilot-sea-huntress.md)).
- **Mijn deel (stap 3):** op een branch, met tests: de inloggegevens van de switch bij de PoE-actie krijgen (de agent vult
  ze uit zijn eigen `cctv_switch`-config, plus `cctv_switch_host_key`); de poortnaam uit de MAC-tabel gebruiken (nu
  `gi{port}`, fout op Catalyst); uplinks nooit cyclen en een allowlist per site; een teller per camera met cooldown.
  Daarna (stap 5) go/no-go door mij na twee weken met goedkeuring per actie.
- **Jona:** stap 1 en 2 (inventarisatie switch, `cctv_switch` aan, topologie nakijken). **Dennie:** akkoord van de boot.
- **Gevraagd:** wanneer stap 1 en 3 passen. **Nog niet beantwoord** (10 december 2026).

- [ ] Dennie laten weten wanneer stap 3 past.
- [ ] De code lezen (`agent/collectors/switch.py`, `runbook/context.py`, `_poe_action`, `set_poe`) en de gaten dichten op een branch.

### 8. Nachtelijke databaseback-up naar DZT-opslag (R2): eerste upload, hersteltest, melding

- **Van wie:** Dennie, mail van 11 december 2026, 13:16 ([mail](mail/2026-12-11-nachtelijke-databaseback-up-dennie.md)).
- **Eerst Jona:** een privé-R2-bucket in het DZT-account, met een token alleen voor die bucket; token en herstelsleutel in
  1Password.
- **Daarna Losseny:** de eerste upload; de kopie uit R2 terugzetten in een aparte testdatabase; Dennie melden zodra de eerste
  geplande nachtelijke run is gelukt én getest is dat een mislukte of gemiste run een melding naar support@dztechnologies.nl stuurt.
- **Stand 11 december 2026:** wacht op Jona (bucket en token). Termijn: niet genoemd.
- **Voorstel Losseny, 16 december 2026:** *"kan de back taken ook worden gemaak zonder kluis dan bewaren we tijdelijk de op
  mijn machine en als de kluis er is dan gooien we het daarin"*. **Gevonden (Claude, 16 december 2026):** de kluis houdt het
  niet tegen; de herstelsleutel staat al alleen op de Mac van Losseny (zie taak 2). Wat ontbreekt is de R2-bucket met token
  (Jona; Jona werkt niet op 16 december 2026). Het token kan tijdelijk op dezelfde plek. Kanttekening: Dennie vroeg token en
  sleutel in 1Password; tijdelijk anders bewaren aan Dennie melden. Zonder bucket kan al: PRO-1405 (schijf), de melding bij
  een mislukte of te oude back-up, de timer klaarzetten. Nog niet besloten.
- **Besluit Losseny, 16 december 2026:** *"laten we de bucket zelf oppapkken"*. Losseny maakt de bucket en het token zelf, in
  plaats van Jona. ~~Nog niet gemeld aan Dennie en Jona.~~ Gemeld op 16 december 2026
  ([mail](mail/2026-12-16-r2-bucket-zelf-en-toegang-cloudflare.md)). **Wacht op Dennie:** toegang tot Cloudflare als Super
  Administrator, op wiens naam het account staat, akkoord om R2 aan te zetten. Of Losseny toegang heeft tot het DZT-account in Cloudflare: [onbekend].
- **Stand 17 december 2026:** Dennie antwoordde op 16 december 2026, 15:35 (*"Wat moet dat moet"*) en nodigde Losseny uit
  ([mail](mail/2026-12-16-cloudflare-toegang-antwoord-dennie.md)). **Nu eerst:** de uitnodiging accepteren, hij verloopt zaterdag
  19 december 2026, 15:26; daarna nakijken of de rol Super Administrator is.
- **Stand 18 december 2026** (Losseny voerde uit, Claude stelde de stappen op en las de uitvoer; besluit Losseny: *"ik wil de neryx back up oppakken vadaag dat heeft hoogste prio"*):
  - **Cloudflare** [gecontroleerd]: Cloudflare-uitnodiging geaccepteerd (gezegd door Losseny). Rol: geen "Members" onder Manage account; Super Administrator *waarschijnlijk* niet. In het account
    "Dennie@dztechnologies.nl's Account" R2 aangezet: $0 per maand, kosten alleen boven het gratis deel, op de kaart die al op het account
    stond (akkoord Dennie, 16 december 2026, op de vraag die de betaalmethode noemde). Let op: Cloudflare opende eerst het eigen account van
    Losseny ("Default account"); daar is niets aangezet.
  - **Bucket** `neryx-db-backup`: EU-jurisdictie (besluit Losseny: *"ja eu"*; het adres heeft `.eu`), Standard, Public Access uit.
  - **Token** `neryx-db-backup-prod` (Object Read & Write, alleen deze bucket) staat **alleen** in `~/backups/r2.env` op prod, rechten 600;
    niet op de Mac en niet in de kluis (voorstel Claude, uitgevoerd door Losseny). Kwijt: in Cloudflare een nieuw token maken.
    Bij het plakken in nano kwamen er 31 spaties achter de Access Key ID; weggehaald met `sed`. Verbinding getest: gelukt.
  - **Server** [gecontroleerd]: `db-backup.sh`, `.service` en `.timer` gelijk aan neryx `61a3cd6` (sha256); publieke sleutel begint met
    `age1gw6s`, gelijk aan de sleutel op de Mac; tijdzone UTC (de timer draait om 03:10 UTC); database `live-db-1`.
  - **Eerste back-up met de hand** [gecontroleerd]: 18 december 2026, 14:55:01 tot 14:58:51 UTC, `exit 0`;
    `supportplus-2026-12-18.dump.age`, 607.955.621 bytes, staat in R2. pg_dump gaf dezelfde waarschuwingen als op 9 december 2026.
  - **Timer aan** (18 december 2026, met sudo) en **terugzetten uit R2 geslaagd** (20 december 2026, 0 fouten). Alles in
    [2026-12-18-back-up-naar-r2-inrichten.md](2026-12-18-back-up-naar-r2-inrichten.md). Hieronder: ~~open~~ timer klaar.
  - ~~**Open:** de timer aanzetten vraagt `sudo`; het wachtwoord van `administrator` staat nergens beschreven (gezocht in dzt-personal,
    roadmap, neryx-plans en de docs van neryx).~~ (vervallen 18 december 2026: Losseny vond het wachtwoord.) Nog open: de nachtruns nakijken, de melding naar support@, Dennie melden.
- **Kluis:** Dennie koos op 16 december 2026 voor Bitwarden EU ([mail](../../intern/kluis/mail/2026-12-16-bitwarden-eu-besluit-en-lokale-back-up.md)),
  in plaats van 1Password uit de mail van 11 december 2026.
  **Teruggedraaid door Dennie**, 16 december 2026, 14:11: Bitwarden on hold, voorkeur 1Password Business EU, eerst een proef
  ([mail](../../intern/kluis/mail/2026-12-16-1password-voorkeur-dennie-en-rapport-jona.md)).
- **Gevonden (Claude, 16 december 2026, documentatie van Cloudflare, niet getest):**
  - Voorstel: de bucket `neryx-db-backup` in de EU-jurisdictie. Dat is later niet te wijzigen. Het adres wordt dan
    `https://<account-id>.eu.r2.cloudflarestorage.com`; `r2.env.example` in neryx heeft het adres zonder `.eu`.
  - Een account-token maken vraagt de rol Super Administrator of het recht om tokens te maken; R2 moet eerst aan staan.
  - De hersteltest in `infra/backup/README.md` (neryx) gebruikt `postgres:16`. Het geslaagde herstel van 9 december 2026
    gebruikte TimescaleDB 2.25.2 met `timescaledb_pre_restore()` en `timescaledb_post_restore()`. README aanpassen: open.
- **Onderzoek naar de bucket (Gevonden, Claude, 16 december 2026; op verzoek van Losseny: *"eerst onderzoek dan een mail naar
  dennie"*; niets getest of in Cloudflare zelf bekeken):**
  - **Welk account:** volgens `docs/tailscale-out.md` (neryx, 13 november 2026) en `plans/operator-online.md` (neryx-plans) staan
    `dztechnologies.dev` en `neryx.io` in het account met de login `amine@dztechnologies.nl`. Amine schreef op 24 november 2026
    dat het plan van neryx.io op het account van Dennie staat en dat Dennie Cloudflare overzet (thread `1a208dbaecb4b173`).
    *Waarschijnlijk* is het "DZT-account" dus hetzelfde account. Wie er nu beheerder is: [onbekend], vragen aan Dennie.
  - **Toegang:** volgens Amine (17 november 2026, thread `1a1e9711f0c592e7`) loopt Cloudflare via Dennie. In de mailbox van
    Losseny is geen uitnodiging voor het account gevonden, alleen inlogcodes van Cloudflare Access.
  - **Rol:** leden beheren kan alleen een Super Administrator; een token op naam van het account vraagt Super Administrator of het
    recht om tokens te maken.
  - **Kosten:** acht dumps van 492 MB zijn samen ongeveer 4 GB; tot 10 GB per maand is gratis. R2 moet wel als abonnement
    aangezet worden. Voor aankopen vraagt Cloudflare een betaalmethode; of dat ook geldt binnen het gratis deel: niet vermeld.
  - **Beveiliging:** een token dat mag schrijven kan oude back-ups *waarschijnlijk* ook wissen of overschrijven; een token zonder
    wisrecht staat niet in de documentatie. Een bucket lock houdt dat tegen. **Voorstel Claude:** 7 dagen vastzetten op het
    voorvoegsel `supportplus-`. Let op: `db-backup.sh` hernoemt een `.partial`-bestand met hetzelfde voorvoegsel en wist het
    daarna; met de lock mislukt dat. Het tijdelijke bestand moet dan een ander voorvoegsel krijgen.
  - **Melding:** de server kan een mislukte run zelf mailen, maar niet melden dat hij zelf uitstaat. **Voorstel Claude:** de
    controle op een gemiste run buiten de server laten draaien. Waar: nog niet besloten.

### 9. Nakijken of Amine nog beheerder is van onze VPN (Headscale)

- **Van wie en wanneer:** gevonden door Claude, 17 december 2026, bij het uitzoeken van de 4G-router; taak op vraag van Losseny (*"heb je dit ergens vast gelegd??"*).
  Hoort bij **PRO-1302** (overdracht van het Headscale-beheer).
- **Gevonden in de repo** (`infra/headscale/config/acl.hujson`, commit `c4df0cb` van 27 november 2026): `group:admins` en `group:operators` bevatten alleen `amine@`. Die mag met SSH op
  productie en met SSH en RDP op de klantlocaties. Amine is sinds 30 november 2026 weg.
- **Niet gecontroleerd:** hoe het nu op de server staat.
- **Besloten op 12 november 2026:** Losseny is beheerder na 30 november (dzt-docs, `src/content/docs/overdracht/tailscale-eruit.md`). Of dat is uitgevoerd: [onbekend].
- **Termijn:** vrijdag 18 december 2026 nakijken (voorstel Claude).

- [ ] Op productie nakijken: gebruikers, machines en de regels die nu gelden.
- [ ] Losseny als beheerder toevoegen en testen dat het werkt, **voordat** Amine eruit gaat.
- [ ] De laptop en de gebruiker van Amine verwijderen; ook zijn SSH-sleutel in `authorized_keys` op productie.
- [ ] De repo gelijk maken aan de server en PRO-1302 bijwerken.

## Ideeën voor later (geen taak)

### Secrets Manager van Bitwarden voor de geheimen van Neryx

- **Herkomst:** gevraagd door Losseny, 12 december 2026 (*"de secrets manager kan ook voor neryx gebruikt wordden toch??"*),
  tijdens de bespreking van de klantdocumentatie en de kluis ([../../intern/kluis/onderzoek-bitwarden-en-passbolt.md](../../intern/kluis/onderzoek-bitwarden-en-passbolt.md) §3h).
  Losseny: *"ja voeg het toe aan beide"*. Een idee, geen besluit.
- **Nu** (README van `~/Projects/neryx`, gelezen door Claude op 12 december 2026): de wachtwoordkluis van Bitwarden,
  collectie Neryx, item `neryx-prod-env` met één verborgen veld per variabele; de waarden worden met de hand in de
  productie-`.env` gezet. Of de collectie al gevuld is: [onbekend].
- **Idee:** de server (en later de agents per site, bijvoorbeeld de Milestone-gebruiker voor de REST API, PRO-1408) halen
  hun geheimen bij het starten zelf op uit Secrets Manager (CLI `bws` of SDK), met een machine-account per server of site,
  alleen lezen, tokens met een einddatum; elke vorige waarde blijft bewaard.
- **Let op:** Teams 20 en Enterprise 50 machine-accounts, daarboven $1 per stuk; het aantal sites: [onbekend]. Kan een
  server Secrets Manager niet bereiken, dan start hij niet zonder lokale kopie. De herstelsleutel van de back-up
  (`backup-age-key`) niet alleen in dit systeem zetten. Of Secrets Manager self-hosted beschikbaar is: [onbekend].
- **Hangt af van:** de keuze voor één kluis (Bitwarden) en voor cloud of self-hosted.

### Neryx bewaakt of de toegang op afstand (TeamViewer) werkt

- **Wat:** Neryx meldt wanneer TeamViewer op een bewaakte computer niet meer draait of niet bereikbaar is, zodat DZT het weet
  vóórdat er iemand bij moet, en iemand ter plaatse het nog op tijd kan herstarten.
- **Van wie en wanneer:** idee van Claude, 11 december 2026, op de vraag van Losseny of er betere oplossingen zijn voor het
  steeds wegvallen van TeamViewer. **Gezegd door Losseny, 11 december 2026:** *"leg 4 sowieso vast"*. Vastgelegd als idee; geen
  besluit om het te bouwen.
- **Aanleiding** (gezegd door Losseny, 11 december 2026): TeamViewer valt vaker weg, ook bij de Sherpa (op 11 december 2026 geen
  toegang tot de oude NUC tot de CTO aan boord is); de oorzaak is nooit onderzocht. Eerdere voorvallen: 7 december 2026
  "toegang geblokkeerd" op beide NUC's van de Sherpa ([../../klanten/my-sherpa/net2/verkenning.md](../../klanten/my-sherpa/net2/verkenning.md) §2g); de
  ronde TV-2026-1017 ([../../intern/teamviewer/teamviewer.md](../../intern/teamviewer/teamviewer.md)).
- **Past bij:** "Monitoring van andere beveiligingsplatformen, niet alleen Milestone" hieronder.
- **Nog uit te zoeken:** wat Neryx precies zou meten (draait de dienst, is het apparaat online in TeamViewer) en of dat kan
  zonder de TeamViewer-API; [onbekend].

### Monitoring van andere beveiligingsplatformen, niet alleen Milestone (toekomstbeeld)

- **Wat:** Neryx breder inzetten dan Milestone XProtect: ook andere beveiligingsplatformen bewaken en herstellen, zoals
  toegangscontrole (bijvoorbeeld Paxton Net2) of een ander VMS.
- **Van wie en wanneer:** idee van Losseny, 10 december 2026, bij de laatste controle van de roadmap voor SubVice: *"miss dys
  monitiring voor security platform ipv alleen milestone"*. **Besluit Losseny, 10 december 2026:** niet in de roadmap voor
  de WBSO 2027 en niet in de mail aan Thomas; wel vastleggen als mogelijk toekomstbeeld.
- **Waarom nu niet** (advies Claude, 10 december 2026, door Losseny overgenomen): de vijf vraagstukken zijn sterk omdat ze
  concreet over Milestone gaan; voor andere platformen zijn er nog geen eigen metingen of knelpunten; en volgens Thomas
  (SubVice, 7 december 2026) kan er later in 2027 een vraagstuk worden bijgevraagd, met meer controle.
- **Wat het kan onderbouwen:** de ervaring met de Net2-overstap bij de MY Sherpa (december 2026: diensten, koppelingen
  zoals CrewBoard, back-up en terugzetten, firmware). Zie [../../klanten/my-sherpa/my-sherpa.md](../../klanten/my-sherpa/my-sherpa.md).
- **Nog doen:** in een sessie in `~/Projects/roadmap` opnemen als toekomstbeeld (met herkomst per item), en in 2027 bekijken
  of er genoeg knelpunten zijn voor een extra WBSO-vraagstuk.

### Slimmere RAM-meldingen: trend in plaats van een vaste grens (idee van Dennie)

- **Wat:** *"als iets over 80% RAM heen gaat en vervolgens beweegt naar de 90% wil je een alarm. Als iets 80% is maar stabiel,
  dan 1x notice, en dat we dan kunnen zeggen "normal situation""* (Dennie, mail van 11 december 2026, 08:51,
  [../../klanten/henz/mail/2026-12-11-drempels-neryx-reactie-dennie.md](../../klanten/henz/mail/2026-12-11-drempels-neryx-reactie-dennie.md)).
- **Stand:** idee, geen taak en geen besluit. Vastgelegd door Claude, 11 december 2026. Het concrete deel (Henz op 85%) is
  HZ-03 in [../../klanten/henz/henz.md](../../klanten/henz/henz.md).
- **Nog doen:** bekijken of het in het portaal als dev-item of in de idee-intake moet.

### Neryx vindt beveiligingslekken bij klanten zo snel mogelijk

- **Van wie en wanneer:** idee van Losseny, 17 december 2026, bij de mail van Dennie over het .NET-lek: *"los hiervan moeten we ook in neryx security achtige dingen
  zoals deze lek bijvoorbeeld zo snel mogelijk proberen te vinden. Details en hoe en wat komen later"*. Geen besluit, geen taak.
- **Gevonden** (Claude, 17 december 2026, in de code; niet getest):
  - De agent van Neryx leest al de geinstalleerde Windows-updates (KB-nummers met datum) en programma's uit (`agent/agent/collectors/changes.py`).
  - De securitybot van het portaal haalt lekken op bij Microsoft, CVE.org en CISA en vergelijkt ze met de **documentatie** in het portaal
    (`beveiliging/bot.mjs`). Daarom staat er vaak "versie onbekend" in het ticket.
  - Een koppeling tussen die twee: niet gevonden.
- **Mogelijke richting** (Claude, voorstel): Neryx geeft door wat er echt geinstalleerd is, de securitybot vergelijkt. Dan is per server te zien of een update nodig is en of die daarna
  is gelukt. Zo bouwen we niet twee keer hetzelfde.
- **Let op:** alleen bij klanten met Neryx; een ontbrekend KB-nummer is geen bewijs dat de update ontbreekt (een latere update kan hem vervangen, algemene kennis).

## Klaar

- **Thomas van SubVice gemaild met de vragen** (onderdeel van taak 4): verstuurd op mijn verzoek op 7 december 2026, 11:24;
  beantwoord door Thomas om 12:07 (één project, geen starter, stage-uren niet meenemen).
- **De branch `verwerking-dennie-6dec` samengevoegd** (onderdeel van taak 4): gedaan op 6 december 2026.
- **De nieuwe PDF's gelezen** (onderdeel van taak 4): door Claude op 6 december 2026; zelf nalezen van T4 en T5 staat bij
  taak 6.
- **De mail over de Client Guardian 0.5.0 gelezen** (onderdeel van taak 4): door Claude op 6 december 2026; of er getest
  gaat worden, is nog niet besloten.


(nog niets)
- **10 december 2026** (mail van Dennie, verwerkt door Claude): taak 7, PoE-reboot via de switch, pilot Sea Huntress.
- **12 december 2026** (Losseny vroeg; Claude schreef): idee Secrets Manager voor Neryx bij Ideeën voor later.

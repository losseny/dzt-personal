# Planning week 50: maandag 7 tot en met vrijdag 11 december 2026

**Opgesteld door:** Claude, op verzoek van Losseny ("ik wil gelijk een duidelijke planning opstellen voor komende week"),
6 december 2026. **Stand:** voorstel; de tijden zijn een indeling door Claude, niet besloten.

**Bronnen** (allemaal in Gmail van Losseny, tenzij anders vermeld):
- M1: Dennie, "Sherpa Paxton", 5 december 2026 ("Gaan jullie maandag sherpa oppakken? ... Belangrijk om deze goed en snel
  op te pakken.").
- M2: Losseny aan Dennie, "Re: Neryx-roadmap definitief: technische check vóór SubVice", 6 december 2026, 00:44.
- M3: Losseny aan Dennie, "Neryx: zeven dingen die mogelijk fout gaan", 6 december 2026, 00:43; antwoord van Dennie,
  6 december 2026, 08:42.
- M4: Losseny aan Dennie, "WBSO en de Neryx-roadmap: drie dingen om samen te beslissen", 6 december 2026, 00:44; antwoord
  van Dennie, 6 december 2026, 10:23.
- M5: Dennie, "Monk modus en Planning", 5 december 2026 (twee blokken van minstens 4 uur per week voor Neryx).
- M6: Losseny aan Jona, "Re: Concept voorstel Bitwarden self-hosted", 5 december 2026 ("Ik probeer je voorstel dit weekend
  door te lezen").
- M7: Dennie, "Re: WBSO en de Neryx-roadmap", 7 december 2026, 06:12: "Pak jij de wbso maar op, ik geloof erin dat dat
  goed komt. Alleen bij echte twijfels, vraag maar raak.. verder gewoon regelen." En: "Ja v2.0 moet vanaf scratch met de
  kennis van V1.0 niet V1.0 als pilaren."
- M8: Dennie, "Neryx Client Guardian 0.5.0: overzicht en voorstel om te testen", 6 december 2026, 21:02 (aan Jona en
  Losseny): "willen jullie bepalen of we hiermee gaan testen?" Voorstel: Jacob een week op 2 tot 3 werkplekken op kantoor.
- M9: Dennie, "Eigen Milestone-trainingen: opzet, graag jullie op- en aanmerkingen", 7 december 2026, 07:13: "Geen haast,
  volgende week is prima."
- M10: Dennie, "Nieuw in het portaal: het teambord en de morning sync", 6 december 2026, 13:30.
- Portaal: `mijn_werk` op 6 december 2026 (SER-849, SER-864 en de Neryx-taken).
- Sherpa: [../../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-06-plan-week-50.md](../../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-06-plan-week-50.md) §2e.
- Gezegd door Losseny, 6 december 2026: niet naar KNHS; de Paxton-training staat los van Sherpa; de CTO zegt geen haast,
  wel deze week afronden.

## Wat vaststaat

| Wat | Wanneer | Bron |
|---|---|---|
| Paxton-training (Net2 Lite) in Breda | donderdag 10 december, 08:15 tot 16:30 | bevestiging Paxton, 2 december 2026 |
| Henz, SER-864 "Flapping Issues" | deadline dinsdag 8 december | portaal |
| Sherpa: overstap op een avond, niet op vrijdag | deze week | B28; CTO via Losseny |
| Reactie aan Dennie op de roadmaps | uiterlijk woensdag 9 december; **al verstuurd** (M2, M4) | B30 |
| WBSO-aanvraag | laatste dag vrijdag 18 december | M4 (Dennie) |
| Twee blokken van minstens 4 uur voor Neryx | elke week | M5 |
| Dennie in Spanje, overdag minder bereikbaar | deze week | B28 |

Tijdsverschil met de MY Sherpa: Nederland min 6 uur. Contact met de boot dus vanaf ongeveer 15:00 Nederlandse tijd.

## Per dag

### Maandag 7 december: WBSO, Jona, en verkennen (nog niets veranderen)

| Tijd | Wat | Toezegging of vraag |
|---|---|---|
| 08:30 tot 09:00 | Dennie antwoorden op M1: ja, Sherpa vandaag gestart (verkenning), overstap woensdagavond als het klaar is. Teambord in het portaal aanzetten (proefweek) | M1; M4 (proefweek) |
| 09:00 tot 11:00 | **WBSO:** ~~de nieuwe PDF's lezen (vooral T4, T5 en de box)~~ **klaar** (gezegd door Losseny, 7 december 2026; in de roadmap commit `54a9d8f`, bronnen B46 tot en met B48); ~~de branch `verwerking-dennie-6dec` in dzt-roadmap samenvoegen~~ **klaar** (zit in main volgens de lokale stand van de roadmap-repo, 7 december 2026); ~~Thomas mailen met de vragen voor SubVice, Dennie in cc~~ de mail aan Thomas staat klaar ([../../../wbso/concepten/mail-4-thomas-subvice-vragen.md](../../../wbso/concepten/mail-4-thomas-subvice-vragen.md)); ~~na akkoord van Dennie versturen~~ **versturen**: Dennie gaf op 7 december 2026 de vrije hand (M7); **verstuurd op 7 december 2026** | M4 (Dennie, punt 1 tot en met 3); besluit Losseny, 6 december 2026: maandagochtend |
| 11:00 tot 11:45 | **Jona antwoorden** op zijn voorstel voor Bitwarden; meteen vragen waar de sleutels nu horen (1Password of Bitwarden, zie "Nog op te helderen"). Met Jona ook kort het voorstel van Dennie bespreken om Client Guardian 0.5.0 te testen (M8), en samen Dennie antwoorden | M6; besluit Losseny, 6 december 2026: naar maandag |
| 11:45 tot 12:30 | **Neryx-back-up, alleen kijken:** loopt de back-up nog (laatste object in R2, datum, grootte); hoeveel schijfruimte is er nog en wanneer is die vol | M3 ("de back-up als eerste"); PRO-1405, PRO-1456 |
| 13:00 tot 15:00 | **Sherpa-verkenning, alleen kijken:** via TeamViewer op beide NUC's; versies, licentie, IP-instellingen, welke ACU's online staan, stand van de nieuwe NUC; uitzoeken hoe Net2 een back-up maakt en terugzet; SER-849 bijwerken. **Geen back-up nodig zolang er niets verandert** (besluit Losseny, 6 december 2026) | §2e fase 0 |
| 15:00 tot 16:30 | **De twee draft-PR's van de Server Guardian lezen** | M2: "pak ik maandag 7 december op, samen met het werk voor Sherpa" |
| 16:30 tot 17:30 | Sherpa: de ingekorte vragen in de groep zetten en het tijdstip voor woensdag voorstellen (aan boord 10:30 tot 11:30) | §2e, vragen aan de CTO |

#### Dagafsluiting maandag 7 december

*Opgesteld door Claude op 8 december 2026, uit de chats, de commits, de verstuurde mail en de uren in het portaal.
"Waarom niet" is een **voorstel** van Claude tot Losseny het bevestigt.*

| Gepland | Stand | Waarom niet / volgende stap |
|---|---|---|
| Dennie antwoorden over Sherpa; teambord aanzetten | niet gedaan (geen verstuurde mail aan Dennie over Sherpa); teambord [onbekend] | [onbekend]. Antwoord aan Dennie kan mee met de stand na de verkenning |
| WBSO: pdf's, branch, mail aan Thomas | **gedaan** (mail aan Thomas 11:24; pdf's en branch al eerder verwerkt) | Thomas antwoordde 12:07 en wacht op de roadmap: deze week sturen |
| Jona antwoorden (Bitwarden, Client Guardian 0.5.0) | niet gedaan (geen verstuurde mail) | *Voorstel:* de middag en avond gingen naar ISO 27001, de TeamViewer-blokkade en het lek. Schuift door |
| Neryx-back-up nakijken | niet gedaan (geen spoor) | Idem. Schuift door |
| Sherpa-verkenning | **deels**: oude NUC gedaan (23:36 tot 00:15); nieuwe NUC open | TeamViewer was 's middags geblokkeerd; pas 's avonds werkte het weer |
| Draft-PR's Server Guardian lezen | niet gedaan | **Toezegging aan Dennie voor maandag (M2) niet gehaald.** Dennie laten weten wanneer wel |
| Vragen aan de CTO in de groep | niet gedaan; wel de vraag om TeamViewer bij te werken (Losseny, 7 december 2026) | De vragen hangen af van de verkenning van de nieuwe NUC |

**Ongepland gedaan:** ISO 27001, basis voor het onderzoek (1:00); het TeamViewer-lek TV-2026-1017 (kantoor-pc bijgewerkt,
tweede ingang per klant uitgezocht, antwoord aan het team; 1:00). Uren in het portaal: 4:15.
Aanvulling 11 december 2026 (gezegd door Losseny): stagegesprekken met Jona en Jakub (30 minuten per gesprek); tussen 13:00 en 14:00 gestopt voor het afscheid bij de oude baan. Uren in het portaal nu 5:15.

### Dinsdag 8 december: Neryx-back-up herstellen, Henz, nieuwe NUC klaarzetten

**Bijgesteld op 8 december 2026** (*voorstel* Claude, na de mail van Dennie van 07:25 die de regie over de
TeamViewer-update bij Losseny legt; nog niet besloten). De tabel hieronder is het oorspronkelijke plan.

| Volgorde | Wat | Waarom nu |
|---|---|---|
| 1 | TeamViewer: concepten nalopen en versturen, de tekst in de groep van de Sea Huntress, verdelen over Jona en Mahir (TV-05, TV-06) | Dennie wil het deze week; de schepen moeten tijd hebben om te reageren |
| 2 | Sherpa: verkenning van de nieuwe NUC afmaken | Nodig voor alles daarna; de back-up en Net2 installeren pas daarna |
| 3 | Henz SER-864 | Deadline vandaag; of die hard is: Dennie vragen |
| 4 | Draft-PR's Server Guardian lezen | Toezegging van maandag, niet gehaald |
| 5 | Neryx-back-up, alleen kijken (stap 1) | Was het monk-blok; het herstel zelf schuift |

**Schuift door:** het monk-blok voor de Neryx-back-up (herstel en melding), Jona antwoorden, de roadmap naar Thomas (vóór
vrijdag), de Sherpa-back-up en Net2 op de nieuwe NUC (na de verkenning).

| Tijd | Wat | Toezegging of vraag |
|---|---|---|
| 08:30 tot 12:30 | **Monk-blok 1, Neryx-back-up:** het Cloudflare-account van Amine overzetten naar DZT, token op naam van DZT, sleutel in 1Password; één echte restore op een losse machine (niet op prod); een melding naar support@ als de back-up mislukt | M3, M4 (Dennie) |
| 13:00 tot 15:00 | **Henz, SER-864** (deadline vandaag) | portaal |
| 15:00 tot 18:00 | **Sherpa fase 1: eerst de back-up van Net2** op de oude NUC en een kopie ervan af, **daarna pas** Net2 op de nieuwe NUC (zelfde versie of nieuwer), nog niet verbonden met de controllers; antwoorden van de CTO verwerken | besluit Losseny, 6 december 2026: back-up vóór de eerste echte handeling; §2e |

#### Tussenstand dinsdag 8 december (rond 11:00)

*Opgesteld door Claude, uit deze sessie, de verstuurde mail en het portaal. De dag is nog niet voorbij.*

| Gepland (bijgesteld) | Stand | Toelichting |
|---|---|---|
| 1. TeamViewer: concepten versturen, verdelen | **gedaan** (versturen); verdelen nog niet nodig | Zeven mails en het WhatsApp-bericht aan de Sea Huntress verstuurd; alle tickets in het portaal op wacht (klant) met een opmerking; SER-887 voor de Sherpa aangemaakt en gekoppeld. Verdelen pas als klanten om een moment vragen |
| 2. Sherpa: verkenning nieuwe NUC | niet gestart | Volgt |
| 3. Henz SER-864 | niet gestart | Deadline vandaag; of die hard is: Dennie nog niet gevraagd |
| 4. Draft-PR's Server Guardian | niet gestart | Toezegging van maandag |
| 5. Neryx-back-up kijken | niet gestart | — |

**Ongepland gedaan:** mail binnengehaald en verwerkt (antwoorden van Dennie, Edwin en Thomas); antwoord aan Dennie en Edwin
over de regie; rollen van het team in de CLAUDE.md; de dagafsluiting in de planning en de skills ingevoerd; uren van
7 december in het portaal gezet. **Later:** groepen in TeamViewer opruimen (TV-07); SER-849 aan het project koppelen (SH-09).

### Woensdag 9 december: testopstelling, reactie op de PR's, 's avonds de Sherpa-overstap

| Tijd | Wat | Toezegging of vraag |
|---|---|---|
| 08:30 tot 12:30 | **Monk-blok 2:** Neryx punt 2 en 3 naspelen op de testopstelling (herstart klaarzetten met een klantaccount; uitgeschakelde gebruiker); kijken wat overlapt met DZT-30 en daar afvinken | M3; PRO-1457; DZT-30 |
| 13:00 tot 15:30 | **Vrij blok:** de reactie op de draft-PR's van de Server Guardian uitschrijven (kan dan al vóór vrijdag naar Dennie), of uitloop van Sherpa of Henz | — |
| 16:00 | **Sherpa: ga of geen ga** (voorwaarden in §2e) | §2e |
| 19:00 tot 22:00 | **Sherpa-overstap**, met Jona (13:00 tot 16:00 aan boord); begint met een verse back-up | SH-02 |

#### Dagafsluiting woensdag 9 december

*Opgesteld door Claude op 9 december 2026, uit de chat, de verstuurde mail, het portaal en de commits in dzt-personal.
"Waarom niet" is een **voorstel** van Claude tot Losseny het bevestigt.*

| Gepland | Stand | Waarom niet / volgende stap |
|---|---|---|
| Monk-blok 2: Neryx punt 2 en 3 naspelen op de testopstelling (PRO-1457) | niet gedaan | *Voorstel:* de ochtend ging naar de mail, de TeamViewer-ronde en de back-up van Neryx (dringender). Schuift naar week 51 |
| Reactie op de draft-PR's van de Server Guardian | niet gedaan | **Toezegging aan Dennie (M2) nog steeds open.** Dennie laten weten wanneer wel |
| 16:00 Sherpa: ga of geen ga; 19:00 de overstap | niet gedaan | Beide NUC's zijn offline (8 december 2026); open punten O-1 tot en met O-4 in het Sherpa-dossier. Nieuwe datum [onbekend] |

**Ongepland gedaan** (tijden uit de verstuurde mail en de commits):
- **Neryx-back-up** (stond op dinsdag): eigen SSH-sleutel op prod, die van Amine eraf; vastgesteld dat de nachtelijke
  back-up nooit draaide; handmatige versleutelde back-up naar de Mac (13:18) en een geslaagde hersteltest; uitkomst gemaild
  aan Dennie; opmerking op PRO-1456. Zie [../../../development/neryx/2026-12-09-back-up-controle.md](../../../development/neryx/2026-12-09-back-up-controle.md).
- **TeamViewer-ronde:** Putten op klaar (SER-878); Gert-Jan van Henz geantwoord (12:31); MY Amara met Scott afgestemd
  (12:24, 14:20), besluit om te wachten.
- **Evos CAM14:** het 48VDC-aansluitblokje gevonden (mail aan Dennie 13:00); Edwin regelt de levering. Zie
  [../../../klanten/evos/evos.md](../../../klanten/evos/evos.md).

**Aanvulling op de dagafsluiting van woensdag 9 december** (*opgesteld door Claude op 11 december 2026*, uit de chats van
9 december 2026 na 14:30, de commits en de verstuurde mail; de dagafsluiting hierboven was om 14:22 geschreven):

| Gepland | Stand na 14:30 | Volgende stap |
|---|---|---|
| 16:00 Sherpa: ga of geen ga; 19:00 de overstap | **deels**: geen overstap, wel de voorbereiding. De NUC's waren 's middags weer online. Het runbook en de scripts van Dennie binnengehaald en gelezen; plan van aanpak §2l; nulmeting op de oude NUC (A1: inventaris en gebruikersexport; nieuw: CrewBoard van IntoAccess, Windows 10, hostnaam `MY815-PAXTON`); uitkomst gemaild aan Dennie (16:56, A2); de Configuration Utility vastgelegd (10 schermafdrukken, A3 deels) | De installatie van Net2 6.00 op de nieuwe NUC mislukte (SQL 2012 heeft PowerShell 2.0 nodig; O-2). Route A (SQL 2019) gekozen en weer vervallen na het bericht van Dennie (meteen v7). Uitwerking op 10 en 11 december 2026 |

**Ongepland gedaan na 14:30:**
- **Uren van 8 en 9 december** in het portaal (tot 14:30; 14 regels).
- **Sherpa:** zie de tabel hierboven; alles in [../../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-09-runbook-dennie-gaat-voor.md](../../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-09-runbook-dennie-gaat-voor.md) §2k, §2l
  en "Zijstap C1".
- Het adres van Evos Rotterdam opgezocht (15:27, aparte chat).

### Donderdag 10 december: training

Paxton-training in Breda, 08:15 tot 16:30. Verder niets gepland; na een avond met de overstap is dat genoeg.

#### Dagafsluiting donderdag 10 december

*Opgesteld door Claude op 11 december 2026, uit de chats van 10 december 2026 (18:59 tot 22:28), de commits en de
verstuurde mail. De training zelf staat niet in de chats.*

| Gepland | Stand | Waarom niet / volgende stap |
|---|---|---|
| Paxton-training Net2 Lite in Breda, 08:15 tot 16:30 | **gedaan** (met Jona); na afloop de vragen van Dennie aan de trainer gesteld | De antwoorden staan in [../../../klanten/my-sherpa/net2/antwoorden-van-paxton.md](../../../klanten/my-sherpa/net2/antwoorden-van-paxton.md) §2m; de slides komen als pdf |

**Ongepland gedaan ('s avonds, 18:59 tot 22:28):**
- **Mail** binnengehaald en vastgelegd: de vragen voor de training, Circet (Sanne), de drempels bij Henz (HZ-02), de
  PoE-pilot bij de Sea Huntress (Neryx-taak 7).
- **Sherpa:** de antwoorden van de trainer en het stappenplan van Paxton verwerkt (§2m); **verstuurd:** de vragen aan
  Paxton-support (19:40, zeven vragen), de antwoorden en de route aan Dennie (19:40), het antwoord op zijn vragen (20:13);
  Dennie akkoord met de route (voorzichtig). Plan voor 11 december 2026 (§2n, U1 tot en met U4 's ochtends, U5 tot en
  met U7 om 15:00). Aankondiging in de WhatsApp-groep van de boot (rond 21:43; SH-13 klaar).
- **WBSO:** de roadmap voor SubVice afgemaakt (geen "prototype" meer, kortere Uitgangssituatie, tijdlijn verbeterd, taal
  nagelopen) en **verstuurd aan Thomas** (rond 21:25, cc Dennie en Arjan Kroes); taak 6 klaar, een dag voor de deadline.
  Idee voor later vastgelegd: monitoring van andere beveiligingsplatformen.
- **Henz:** de drempels van Neryx in de code uitgezocht (HZ-02); antwoord aan Dennie als concept, gepland voor 11 december
  2026, 08:00 (aparte chat).
- **TeamViewer:** Mahir gevraagd voor de Sea Huntress; Amara zonder iemand aan boord (besluit Losseny) en Circet zodra Sanne
  toegang geeft ook bij Mahir; concept-antwoord aan Sanne (aparte chat; [../../../intern/teamviewer/teamviewer.md](../../../intern/teamviewer/teamviewer.md) §1c).

**Nog open uit deze dagen:** de reactie op de draft-PR's van de Server Guardian (toezegging aan Dennie, M2); Neryx punt 2
en 3 (PRO-1457); ~~de uren van 9 december na 14:30~~ ~~en van 10 december~~ (beide in het portaal gezet, 11 december 2026); de stand "nog niet verstuurd" bij bron B53 in
`~/Projects/roadmap` bijwerken (vanuit dzt-personal alleen lezen).


### Vrijdag 11 december: afronden en melden

**Nieuw op 11 december 2026, 09:36** (antwoord Paxton-support; vastgelegd door Claude): **niet naar v7**, want de SDK, en
daarmee CrewBoard, werkt niet met v7. Advies van Paxton: 6.00 naar 6.07.13622 naar **6.09**. G1 is daarmee beantwoord, maar
het doel van U3 en U4 verandert. Dennie gaf op 10 december 2026 akkoord op v7, dus eerst Dennie laten weten (SH-15). Zie
[../../../klanten/my-sherpa/net2/antwoorden-van-paxton.md](../../../klanten/my-sherpa/net2/antwoorden-van-paxton.md) §2o. Dennie zette een agenda-afspraak "Sherpa paxton
upgrade" van 12:00 tot 18:30 (uitnodiging 10 december 2026, 23:09).

**Bijgesteld op 11 december 2026, rond 11:30** (gezegd door Losseny: iemand aan boord om 07:30 EST, voorbereiding nog niet
gedaan): ga of geen ga rond 12:00; U1 tot en met U4 vóór 13:30; U5 en U6 om 13:30. Het volledige plan staat in
[../../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-11-plan-6-09.md](../../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-11-plan-6-09.md) §2p; de tabel hieronder is verouderd.

**Bijgesteld op 10 december 2026** (besluit Losseny: "morgen toch updaten"; strakker gemaakt op aanwijzing van Losseny:
"een bericht versturen gaat niet 1 uur lang duren"; de roadmap voor SubVice is al op 10 december 2026 verstuurd; uitwerking Claude, zie
[../../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-11-plan-v7-oude-nuc.md](../../../klanten/my-sherpa/net2/eerdere-plannen/2026-12-11-plan-v7-oude-nuc.md) §2n):

| Tijd | Wat | Toezegging of vraag |
|---|---|---|
| 08:30 | Paxton-support nakijken en het bericht aan de boot sturen (update vandaag; deuren werken door; om 15:00 iemand bij de deuren) | Sherpa §2n |
| 08:45 tot 10:00 | Vastleggen op de oude NUC: Triggers and Actions (SH-11), rest van A3, Entry en disarming (SH-12) | SH-11, SH-12 |
| 10:00 | Nog geen antwoord van Paxton: bellen; daarna de bestanden downloaden | §2n G1, G2 |
| doel 11:00 | **Ga of geen ga** voor U1 tot en met U4 (de deuren worden niet geraakt) | §2n |
| 11:00 tot 15:00 | **U1 tot en met U4** op de oude NUC: CrewBoard stoppen en Create copy; controllers uitvinken; tussenversies; v7 | §2n |
| 15:00 | **U5 tot en met U7** met de bemanning bij de deuren: deuren één voor één aanvinken (firmware), testen, CrewBoard, afronden | §2n |
| daarna | Vastleggen, uren, Dennie melden | — |


| Tijd | Wat | Toezegging of vraag |
|---|---|---|
| 08:30 tot 10:30 | **Sherpa afronden:** vastleggen wat er is aangetroffen, ticket SER-849 sluiten, uren boeken, Dennie op de hoogte; de oude NUC blijft ongewijzigd bewaard | §2e fase 3 |
| 10:30 tot 12:30 | **Neryx punt 4:** nakijken hoe de shell op afstand staat op de vijf actieve sites (Putten, MY Sea Huntress, Henz, office-desktop, superyachttechhub); **alleen melden aan Dennie, niets wijzigen** | M3 (Dennie) |
| 13:00 tot 14:00 | Neryx punt 5, 6 en 7 als dev-items in het portaal zetten | M3 (Dennie: "geen haast, wel als dev-item") |
| 14:00 tot 15:00 | Dennie laten weten wat je van de twee draft-PR's van de Server Guardian vindt (als dat woensdag nog niet is gebeurd) | M2: "daarna laat ik je weten wat ik ervan vind" |
| 15:00 tot 17:00 | Uren schrijven, ticketstand nalopen, de planning voor week 51 | — |

### Zaterdag 12 december: mail beantwoorden, klantdocumentatie en kluis (niet gepland)

**Dagafsluiting** (Claude, 12 december 2026; uit de chat, de commits en Gmail). Niets van deze dag stond in de planning;
alles is "ongepland gedaan".

- Openstaand werk en mail nagelopen; zes antwoorden opgesteld, samen nagelopen en aan het eind van de middag verstuurd: klantdocumentatie
  (Dennie), kluis (Jona en Dennie), monitoringmeldingen (Dennie), tickets sluiten (Jona en allen), Evos-licentie
  (Dennie), RAM-drempel Henz (Dennie).
- Klantdocumentatie besproken en vastgelegd: [../../../intern/klantdocumentatie/klantdocumentatie.md](../../../intern/klantdocumentatie/klantdocumentatie.md).
- Kluis onderzocht (Bitwarden, OpenBao, Passbolt, Hetzner): idem, §3e tot en met §3i.
- Skill `schrijf-mail` gemaakt; idee interne assistent vastgelegd
  ([../../../intern/ideeen/idee-interne-assistent-agent.md](../../../intern/ideeen/idee-interne-assistent-agent.md)).
- Doorgeschoven naar week 51: WBSO-feedback aan SubVice, opzet Milestone-trainingen (Losseny: *"laten we dit later doen"*).

**Urenvoorstel** (Claude, 12 december 2026; afgerond op kwartieren naar boven). **Nog niet in het portaal.** Het gat tussen
09:41 en 10:31 blijft leeg (Losseny: *"gat is geen probleem"*).

| Van | Tot | Duur | Waarop | Omschrijving |
|---|---|---|---|---|
| 09:23 | 09:41 | 0:30 | DZ Technologies internal · Admin | Openstaand werk en mail nagelopen; mail Dennie "planning volgende week" als taak vastgelegd |
| 10:31 | 11:39 en 12:33 tot 12:47 | 1:30 | DZ Technologies internal · Admin | Klantdocumentatie: opzet Dennie in Drive en de code van het portaal vergeleken, vier vragen van Dennie besproken |
| 11:39 | 12:33 | 1:00 | DZ Technologies internal · Admin | Kluis voor wachtwoorden onderzocht (Bitwarden, OpenBao, Passbolt, Hetzner); voorstel Jona gelezen |
| 12:47 | 13:22 | 0:45 | DZ Technologies internal · Admin | Antwoord aan Dennie over de klantdocumentatie met voorstel Drive-structuur (concept) |
| 13:22 | 14:19 | 1:00 | DZ Technologies internal · Admin | Reactie aan Jona en Dennie over de kluis (concept); skill voor het schrijven van mails |
| 14:24 | 14:48 | 0:30 | DZ Technologies internal · Admin | Monitoringmeldingen: werkwijze en antwoord aan Dennie (concept); idee interne assistent onderzocht |
| 14:48 | 14:56 | 0:15 | DZ Technologies internal · Admin | Antwoord aan Jona over tickets sluiten (concept); HVC nagekeken; mails ASWF en Neryx vastgelegd |
| 14:21 en 14:56 | 15:07 | 0:15 | Extra PTZ-camera CAM14-RTO · Project Management | Licentie Evos nagekeken in het portaal; antwoord aan Dennie (concept) |
| 15:07 | 15:12 | 0:15 | Henz Saasveld - Bijgebouw · Support with contract | RAM-drempel Henz 85/90 (HZ-03); antwoord aan Dennie (concept) |

Totaal **6:00**. Uit het voorstel gelaten: de vraag over de USB-stick (09:41) en het maken van de uren. Open: of de uren in
het portaal gezet worden, en of de klantdocumentatie en de kluis op Admin blijven.

## Niet deze week (tenzij er tijd over is)

- Op- en aanmerkingen op de opzet voor eigen Milestone-trainingen (M9): "volgende week is prima", dus week 51.

- PRO-1458: nakijken wat er in de productiedatabase staat over de playbooks (toegezegd in M2: "dat kijk ik na"; geen datum).
- PRO-1459: ONVIF voor een herstart van de camera. Dennie koos in M4 voor PoE eerst, dus minder dringend.
- Het derde idee uit M4 (bewijs over de bewaartermijn) laten toetsen voor de WBSO.
- De overige Neryx-taken in het portaal.

## Nog op te helderen

1. **1Password of Bitwarden?** Dennie schrijft (M3, M4) dat de sleutels in de 1Password-vault van DZT komen, die Jona inricht.
   Jona stelt Bitwarden self-hosted voor (M6), en in de Sherpa-notities staat Bitwarden. Waar de TeamViewer-gegevens van de
   Sherpa en de Neryx-sleutel nu horen: vragen aan Jona op maandag.
2. **KNHS:** Losseny gaat niet. In [../../../klanten/knhs/knhs.md](../../../klanten/knhs/knhs.md) staan KN-03 tot en met KN-05 nog op zijn naam; weten Dennie en Mahir het?
3. **SER-864 (Henz):** staat op naam van Losseny (portaal, aangemaakt door Dennie op 3 december 2026, deadline
   8 december 2026, Care). Volgens de omschrijving gaat het om controles zonder configuratiewijzigingen (opnameregels en
   post-buffer, logs van de Recording Server, opnamegaten in de Smart Client), en "goed om even te checken / in te plannen".
   *Tegenstrijdig:* het teamoverleg van 3 december 2026 (B28) zegt "Iemand moet een check bij Hens inplannen, niet per se
   deze week". Of de deadline van dinsdag hard is: vragen aan Dennie. Kennisartikel dat het portaal voorstelt: "Opname
   springt steeds aan en uit bij opnemen op beweging" (Ongetest).
4. **Monk-blokken:** wie vangt dinsdag- en woensdagochtend meldingen op (vraag uit het antwoord van Losseny op M5)?

## Logboek

- **11 december 2026** (Claude, na akkoord Losseny): maandag 7 december nagelopen. Toegevoegd: stagegesprekken met Jona en Jakub, 1:00 (gezegd door Losseny: "30 min per gesprek"), op DZ Technologies internal, HR. Gezegd door Losseny: tussen 13:00 en 14:00 gestopt en weggegaan (afscheid bij de oude baan), dat verklaart het gat 's middags. Maandag nu 5:15, de week 42:30. Niet ingediend.
- **11 december 2026** (Claude, na akkoord Losseny): uren van woensdag 9 december na 14:30 in het portaal gezet: Sherpa 2:45 op Configuration (twee regels). Het opzoeken van het adres van Evos niet geschreven (besluit Losseny: "evos mag eruit"). Heel woensdag nagelopen: de ochtend stond al volledig in het portaal; woensdag nu 9:00. Niet ingediend.
- **11 december 2026** (Claude, na akkoord Losseny): uren van donderdag 10 december in het portaal gezet, 13:45 in totaal (training 8:15, reistijd Breda 2:15 heen en terug, avond 3:15; gezegd door Losseny: reistijd 2:15, trainingstijd klopt, pauze niet erbij). Niet ingediend.
- **11 december 2026** (Claude, na akkoord Losseny): uren van vrijdag 11 december in het portaal gezet, 8:15 in totaal (stand-up 0:15 op Team meeting, Sherpa 6:30, intern 1:30; pauze 11:30 tot 11:45 niet geteld, gezegd door Losseny). Niet ingediend. Voor donderdag 10 december staan nog geen uren in het portaal.
- **11 december 2026** (Losseny, vrijdagavond): Sherpa, Entry bijgewerkt (paneel in gebruik op 4.02.16916, alles werkt); de Net2-update verschoven naar maandag 14 december 2026 (akkoord CTO gevraagd). Zie [../../../klanten/my-sherpa/net2/plan-update-naar-v7.md](../../../klanten/my-sherpa/net2/plan-update-naar-v7.md) §2s.

- **11 december 2026** (Claude, op verzoek van Losseny): vrijdag bijgesteld naar het plan in Sherpa §2p (6.09, iemand aan boord om 13:30).

- **11 december 2026** (Claude, op verzoek van Losseny: "laten we alles vastleggen"): bij vrijdag het antwoord van Paxton-support (6.09 in plaats van v7) en de agenda-afspraak van Dennie.

- **11 december 2026** (Losseny: "leg alles vast wat ik woensdag en gister heb gedaan"; Claude schreef): aanvulling op de dagafsluiting van woensdag 9 december (na 14:30) en de dagafsluiting van donderdag 10 december.

- **10 december 2026** (Losseny: "ik wil de update morgen echt gedaan hebben"): U1 tot en met U4 naar de ochtend; alleen U5 tot en met U7 om 15:00 met de bemanning.

- **10 december 2026** (besluit Losseny): vrijdag bijgesteld voor de update van de Sherpa naar v7 op de oude NUC.

- **9 december 2026** (skill `uren-van-de-dag`, akkoord Losseny: "ja zet maar in"): uren van dinsdag 8 december (6:15, 7 regels) en woensdag 9 december tot 14:30 (6:15, 7 regels) in het portaal gezet. Henz op "Support with contract" en de TeamViewer-ronde op "DZ Technologies internal · Admin" (keuze Claude, niet bevestigd). Week nog niet ingediend; weektotaal 16:45.

- **9 december 2026** (Losseny vroeg alles vast te leggen; Claude schreef): dagafsluiting voor woensdag 9 december.

- **8 december 2026** (besluit Losseny: elke dag ook vastleggen wat er gedaan is, wat open is en waarom niet; Claude voerde uit): dagafsluiting voor maandag 7 december toegevoegd; dinsdag bijgesteld na de mail van Dennie over de TeamViewer-regie.
- **8 december 2026** (skill `uren-van-de-dag`, akkoord Losseny): uren van maandag 7 december 2026 in het portaal gezet, 8 regels, totaal 4:15 (WBSO 0:30, Sherpa 1:30, TeamViewer 1:00, ISO 27001 1:00, dag voorbereiden 0:15). Week nog niet ingediend.
- **6 december 2026** (Losseny vroeg, Claude schreef): eerste versie.
- **6 december 2026** (besluit Losseny): verplaatst naar `planning/2026/december/`.
- **6 december 2026** (besluiten Losseny): maandag alleen verkennen, de Sherpa-back-up pas vlak vóór de eerste echte
  handeling (dinsdag) en opnieuw bij de overstap; de WBSO-taken en het antwoord aan Jona naar maandagochtend. Woensdagmiddag
  is daardoor vrij gekomen. SER-864 nagekeken: staat op naam van Losseny.
- **7 december 2026** (gezegd door Losseny; nagegaan door Claude in de roadmap-repo): de PDF's zijn gelezen en verwerkt
  (`54a9d8f`), de branch `verwerking-dennie-6dec` zit in main; de mail aan Thomas is verstuurd. Het WBSO-blok van maandag is af.
- **7 december 2026** (verstuurd door Claude op verzoek van Losseny): antwoord aan Dennie in de WBSO-draad: "Is goed,
  begrepen. Dan zal ik de verantwoordelijkheid voor de WBSO op me nemen: ik rond de roadmap af en stuur hem naar SubVice."
- **7 december 2026** (nieuwe mail, Claude): M7 tot en met M10 toegevoegd; de mail aan Thomas kan weg (M7); Client
  Guardian 0.5.0 bij het gesprek met Jona; de Milestone-trainingen naar week 51.
- **6 december 2026** (Gevonden, Claude, bij `git init`): de mail aan Thomas is al geschreven en ligt ter bevestiging bij
  Dennie (`wbso/mail-4` en `wbso/mail-5`); het maandagblok aangepast.
- **12 december 2026** (Claude, op verzoek van Losseny: *"leg dit vast in dzt personal"*): dagafsluiting en urenvoorstel van zaterdag 12 december, 6:00; nog niet in het portaal.

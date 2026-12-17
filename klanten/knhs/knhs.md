# Klant KNHS: upgrade naar XProtect 2026 R2 (8 december 2026)

**Stand:** 17 december 2026: Windows-updates (.NET, IIS) op 16 december 2026 geïnstalleerd ([mail](mail/2026-12-16-windows-updates-cameraserver-mahir.md)); Neryx installeren (SER-888) staat op naam van Losseny. Stand 11 december 2026: **de upgrade is op 8 december 2026 afgerond** door Mahir, zonder rollback ([mail](mail/2026-12-08-upgrade-xprotect-2026-r2-afgerond-mahir.md)); nog open: Neryx bij KNHS installeren (Mahir met Jona, op afstand). Eerste stand: 3 december 2026 · **Bron:** B23 (mail van Dennie,
[bronnen/2026-12-03-mail-knhs-taken.md](bronnen/2026-12-03-mail-knhs-taken.md)), B02 (dzt-docs, runbook
`mobile-server-certificaat.md`), B28 (verslag van het teamoverleg van *waarschijnlijk* 3 december 2026,
[../../intern/overleg/2026-12-03-verslag-teamoverleg.md](../../intern/overleg/2026-12-03-verslag-teamoverleg.md)). · **Opgesteld door:** Claude, op verzoek van Losseny (3 december 2026).

**Waarom dit bestand bestaat:** Losseny heeft in dit project drie taken met harde data, en is op dinsdag 8 december 2026
de eerste escalatie terwijl Dennie in het buitenland is. Hier staan de taken, de data en de vragen die vóór dinsdag
beantwoord moeten zijn.

**WBSO:** een upgrade en ingebruikname zijn beheer; dit telt niet als S&O (Regeling art. 2 onder s; zie
[../wbso/00-spelregels.md](/Users/losseny/Projects/roadmap/wbso/00-spelregels.md) §3). *Wie/wanneer:* inschatting Claude, 3 december 2026.

## 1. Wat de mail zegt

*Bron:* B23. *Wie:* **besluit** Dennie (taakverdeling), datum van de mail [onbekend].

- **Moment:** KNHS gaat over op dinsdag 8 december 2026 om 09:00. Dennie is dan in Spanje; "vóór vrijdag moet alles rond
  zijn". *Waarschijnlijk* gaat het om een upgrade naar XProtect 2026 R2 ("Generale repetitie 2026 R2").
- **Overleg:** "morgen om 16:30" (online). Afhankelijk van de datum van de mail is dat donderdag 3 of vrijdag 4 december 2026.

| Wie | Taak | Wanneer | Ticket |
|---|---|---|---|
| Mahir (leiding op locatie) | Generale repetitie 2026 R2 op kantoor, met rollback, plus advies | vrijdag 4 december, 12:00 | PRO-1419 |
| Mahir | ANPR-advies: door of niet door | vrijdag 4 december, 12:00 | PRO-1041 |
| Mahir | Draaiboek met rollback | concept vrijdag 4 december 12:00; af maandag 7 december | PRO-1024 |
| Mahir | Camera-inventaris en nulmeting | maandag 7 december | PRO-1020, PRO-1021 |
| Mahir | Een uur vooraf op de server via Piet (als hij bevestigt) | maandag 7 december, 10:00 | — |
| Jona (alleen als er tijd is; focus DSV) | Opslag en schijven nakijken | maandag 7 december | PRO-1025 |
| Jona | Op locatie: tests, camera's, mobile | dinsdag 8 december | — |
| **Losseny** (met Mahir, op afstand) | **Hostnaam van het certificaat bepalen en aan Martin bevestigen** | **vrijdag 4 december** | — |
| **Losseny** | **Draaiboek van Mahir meelezen** | **vrijdag 4 december** | PRO-1024 |
| **Losseny** | **Op afstand meekijken, eerste escalatie** | **dinsdag 8 december, vanaf 09:00** | — |
| Allemaal | Eigen stand meenemen naar het overleg | "morgen" 16:30 | — |

## 1a. Stand na het teamoverleg (B28, *waarschijnlijk* 3 december 2026)

*Bron:* B28, onderdeel "KNHS upgrade: stand en voorbereiding". Wie elk advies gaf, staat er niet bij: [onbekend], tenzij
genoemd. Alles hieronder is **gezegd** in het overleg, niet nagegaan door Claude (het gaat om de installatie bij de klant).

**Stand:**
- Er draait een camera op kantoor, maar die geeft een imaging-error in de eBUS-player. Mahir kijkt er op 4 december 2026
  op kantoor naar, na een klus bij Port of Rotterdam. Welke camera en waarvoor: [onbekend].
- Mahir doet op 4 december 2026 op kantoor een **test-upgrade**; Jacob heeft de installers klaargezet. Dit past bij de
  generale repetitie uit B23 (PRO-1419).
- Mahir krijgt "als het goed is" op **maandag 7 december 2026** toegang bij de klant (zoals in B23).
- **Gezegd:** de upgrade zelf is routine; het onzekere deel zijn de **LPR-camera's**, die niet op kantoor na te bootsen
  zijn. Dat sluit aan bij het ANPR-advies (PRO-1041).
- **Testlicentie:** volgens Dennie is een testlicentie voor "2022 Express" *waarschijnlijk* niet meer te krijgen
  (hooguit circa drie versies terug); anders de dichtstbijzijnde licentie. Jona regelt dit, eventueel via Sjaan.

**Adviezen voor de upgrade** (gezegd in het overleg; wie: [onbekend]):

| # | Advies |
|---|---|
| A-1 | Hikvision bellen en online zoeken naar de LPR-compatibiliteit; de firmware van de LPR-camera **niet** updaten |
| A-2 | Legacy device packs meeinstalleren |
| A-3 | Upgraden met een **testlicentie**, niet met de huidige licentie, zodat er een fallback is |
| A-4 | Een rollback-optie hebben; nagaan of **2023 R1 direct naar 2026 R1** kan of dat er een tussenstap nodig is (Jona belt desnoods op 4 december 2026 met Mahir de support van Milestone) |
| A-5 | Bij Piet nagaan of het **administrator-account van de installatie** beschikbaar is (databaserechten; "eerder vaker misgegaan") |
| A-6 | Iedereen werkt de KNHS-tickets bij met wie wat gedaan heeft; afspraken met Piet schriftelijk vastleggen |

**Wat botst of onduidelijk is** (*Gevonden*, Claude, 3 december 2026):

1. **Doelversie:** B23 spreekt van "Generale repetitie 2026 R2", B28 van een upgradepad "2023 R1 naar 2026 R1". Of het
   doel R1 of R2 is: [onbekend] (vraag K-8). De **huidige versie** is volgens B28 2023 R1; dat stond nog niet in de roadmap.
2. **"2022 Express":** de huidige versie is volgens B28 2023 R1. Waarom dan een testlicentie voor 2022, en is de editie
   Express? [onbekend] (vraag K-9).
3. **K-7 deels beantwoord:** Mahir heet Mahir Ezmar en doet ook klussen voor DZT elders (Port of Rotterdam); Piet is
   *waarschijnlijk* de contactpersoon aan de kant van KNHS (hij moet het administrator-account en de toegang regelen).
   Jacob is nieuw in de roadmap (zette de installers klaar); zijn rol: [onbekend].

De adviezen A-2 tot en met A-5 horen ook in het draaiboek; zie de aanvulling in §3.

## 2. Vragen vóór vrijdag

*Opgesteld door:* Claude, 3 december 2026. **Voorstel, niet besloten.** Wat technisch is, is algemene kennis van Claude en
nog niet gecontroleerd voor deze installatie.

| # | Vraag | Waarom belangrijk | Aan wie |
|---|---|---|---|
| K-1 | **Welk certificaat bedoelen we:** dat van de Mobile Server (app en webclient), dat van de versleuteling tussen de servers van XProtect, of een ander? | De hostnaam en de route verschillen per soort. Voor de Mobile Server bestaat een runbook (B02 `runbooks/mobile-server-certificaat.md`, routes A tot en met D, met terugzetten) | Dennie of Mahir |
| K-2 | **Welke naam gebruiken de clients:** de interne servernaam, een interne FQDN, of een externe DNS-naam? Moeten er meerdere namen in het certificaat (SAN)? | *Waarschijnlijk* moet de naam in het certificaat precies overeenkomen met het adres dat de app, de Smart Client of de andere servers gebruiken; anders werkt de verbinding niet of geeft hij een waarschuwing | Mahir, met de netwerkbeheerder van KNHS |
| K-3 | **Wie is Martin** (klant, IT-partner of certificaatleverancier), en levert hij het certificaat of alleen de DNS? | Bepaalt welke route uit het runbook geldt (eigen CSR, `.pfx`, `.crt`, Let's Encrypt) | Dennie |
| K-4 | **Hoe kijkt Losseny dinsdag op afstand mee?** Welke verbinding (VPN van de klant, RDP, iets anders), en is die vóór dinsdag getest, bijvoorbeeld tijdens het uur via Piet op maandag? | Zonder geteste verbinding geen eerste escalatie | Mahir |
| K-5 | **Wie beslist dinsdag over terugdraaien**, en volgens welke criteria en tijdslimiet? Staat dat in het draaiboek? | Dennie is in Spanje; Losseny is de eerste escalatie, Mahir leidt op locatie | Dennie, voor vrijdag vastleggen in PRO-1024 |
| K-6 | **Draait Neryx bij KNHS?** Zo ja: werkt de agent met 2026 R2 (MilestonePSTools-versie), en wordt de site tijdens de upgrade in onderhoud gezet om een stroom meldingen te voorkomen? | De agent leest Milestone uit via MilestonePSTools; een nieuwe versie van XProtect kan dat raken | Losseny |
| K-8 | **Is de doelversie 2026 R1 (B28) of 2026 R2 (B23)?** (toegevoegd 3 december 2026) | Bepaalt het upgradepad, de device packs en de testlicentie | Mahir of Dennie |
| K-9 | **Waarom een testlicentie voor "2022 Express"** als KNHS volgens B28 op 2023 R1 draait? Welke editie heeft KNHS? (toegevoegd 3 december 2026) | Een verkeerde testlicentie maakt de fallback (A-3) onbruikbaar | Jona |
| K-7 | ~~**Wie zijn Mahir en Piet?**~~ Deels beantwoord door B28 (3 december 2026), zie §1a punt 3. Nog open: contactgegevens, en de rol van Jacob. Mahir staat nog niet in de roadmap; Piet *waarschijnlijk* aan de kant van de klant | Contactgegevens voor dinsdag | Dennie |

## 3. Waar Losseny op let bij het meelezen van het draaiboek (vrijdag)

*Voorstel* Claude, 3 december 2026, op basis van het runbook voor de Mobile Server (B02) en algemene kennis:

- **Vooraf:** een volledige back-up van de configuratie en de database van XProtect, met de plek waar die staat; de huidige
  versie en licentie genoteerd; de nulmeting (PRO-1021) als vergelijkingspunt.
- **Certificaat:** het huidige certificaat noteren (hash en poort, zoals in het runbook, §3) en een terugzetstap.
- **Terugdraaien:** wanneer (criteria, tijdslimiet), wie beslist, en welke stappen; getest tijdens de generale repetitie
  (PRO-1419).
- **Na de upgrade:** de controles uit het runbook (§4) voor de Mobile Server, de camera's tegenover de inventaris, opnames
  aanwezig, en de mobiele app.
- **Uit het teamoverleg (B28):** de adviezen A-2 tot en met A-5 (legacy device packs, testlicentie als fallback,
  upgradepad en rollback, administrator-account met databaserechten). *Toegevoegd door Claude, 3 december 2026.*
- **Communicatie:** wie belt wie, met de telefoonnummers van Mahir, Jona, Piet en Martin.

## 4. Na het project

- Een **klantdossier** `klanten/knhs.md` in dzt-docs, met het nieuwe certificaat in de frontmatter (`certificaten`), zodat de
  dagelijkse controle op de vervaldatum het meeneemt (B02, README van dzt-docs). Er is nu geen dossier voor KNHS.
  *Voorstel* Claude, 3 december 2026.

## 5. Acties voor Losseny

| Id | Actie | Wanneer | Stand |
|---|---|---|---|
| KN-01 | Vragen K-1 tot en met K-3 beantwoorden en de hostnaam van het certificaat aan Martin bevestigen | vrijdag 4 december 2026 | ~~open~~ vervallen (vastgelegd door Claude, 11 december 2026): de upgrade is op 8 december 2026 afgerond door Mahir; Losseny ging niet (6 december 2026) |
| KN-02 | Het draaiboek van Mahir (PRO-1024) meelezen met de punten uit §3 | vrijdag 4 december 2026 | ~~open~~ vervallen (vastgelegd door Claude, 11 december 2026): de upgrade is op 8 december 2026 afgerond door Mahir; Losseny ging niet (6 december 2026) |
| KN-03 | De verbinding voor dinsdag testen (K-4) en de afspraken over terugdraaien helder hebben (K-5) | uiterlijk maandag 7 december 2026 | ~~open~~ vervallen (vastgelegd door Claude, 11 december 2026): de upgrade is op 8 december 2026 afgerond door Mahir; Losseny ging niet (6 december 2026) |
| KN-04 | Nagaan of Neryx bij KNHS draait (K-6) | vóór dinsdag 8 december 2026 | ~~open~~ vervallen (vastgelegd door Claude, 11 december 2026): de upgrade is op 8 december 2026 afgerond door Mahir; Losseny ging niet (6 december 2026) |
| KN-05 | Dinsdag op afstand meekijken, eerste escalatie | dinsdag 8 december 2026, vanaf 09:00 | ~~open~~ vervallen (vastgelegd door Claude, 11 december 2026): de upgrade is op 8 december 2026 afgerond door Mahir; Losseny ging niet (6 december 2026) |
| KN-06 | Eigen stand meenemen naar het overleg ("morgen 16:30") | donderdag 3 of vrijdag 4 december 2026 | ~~open~~ vervallen (vastgelegd door Claude, 11 december 2026): de upgrade is op 8 december 2026 afgerond door Mahir; Losseny ging niet (6 december 2026) |
| KN-07 | Datum van de mail aanvullen in B23 | — | open |
| KN-08 | Met Mahir de upgrade doornemen (B28) | zondag 6 december 2026 | ~~open~~ vervallen (vastgelegd door Claude, 11 december 2026): de upgrade is op 8 december 2026 afgerond door Mahir; Losseny ging niet (6 december 2026) |

**Acties van anderen** (B28; ter informatie):

| Wie | Actie | Wanneer |
|---|---|---|
| Jona | Piet bellen over de communicatie en de toegang voor Mahir | vóór maandag 7 december 2026 |
| Jona | Testlicentie "2022 Express" regelen, eventueel via Sjaan, anders de dichtstbijzijnde licentie | [onbekend] |
| Jona | Desnoods met Mahir de support bellen over het upgradepad 2023 R1 naar 2026 R1 | 4 december 2026 |
| Jona | Het KNHS-onderzoek ("artefact") van Mahir in de kennisbank zetten | [onbekend] |
| Mahir | Imaging-error in de eBUS-player bekijken; test-upgrade op kantoor | 4 december 2026 |

## Logboek

- **3 december 2026** (Losseny leverde B23 aan; Claude analyseerde): eerste versie.
- **3 december 2026** (besluit Losseny): verplaatst van `internal/knhs-project-2026-12.md` naar `internal/clients/knhs.md`.
- **3 december 2026** (Losseny leverde B28 aan; Claude verwerkte): §1a (stand, adviezen, botsing 2026 R1/R2), vragen K-8 en
  K-9, K-7 deels beantwoord, actie KN-08 en de acties van anderen.
- **6 december 2026** (gezegd door Losseny in een sessie met Claude): "ik ga niet naar knhs". De acties KN-03 tot en met
  KN-05 op naam van Losseny staan daarmee ter discussie; wie ze overneemt en of Dennie dat weet: [onbekend].
- **11 december 2026** (mail van Mahir van 8 december 2026, opgehaald door Claude op verzoek van Losseny): upgrade naar 2026 R2 afgerond, geen rollback, eindtest met Piet doorgelopen. KN-01 tot en met KN-06 en KN-08 vervallen. Nog open bij anderen: Neryx bij KNHS installeren (Mahir met Jona). KN-07 (datum in B23) blijft open.
- **15 december 2026** (opgehaald door Claude op verzoek van Losseny): Dennie vraagt Jona of Neryx al staat (SER-888, todo sinds 8 december 2026) en vraagt Losseny Jona te helpen ([mail 13 december](mail/2026-12-13-neryx-al-geinstalleerd-dennie.md)). Bij KNHS ook .NET-tickets SER-913, SER-915 en SER-917 in Triage; volgens Dennie is KNHS een klant zonder contract (eerst akkoord).
- **17 december 2026** (opgehaald door Claude op verzoek van Losseny): Windows-updates op KNHS-VIDEO-1 uitgevoerd door Martin en gecontroleerd door Mahir, 16 december 2026 ([mail](mail/2026-12-16-windows-updates-cameraserver-mahir.md)). SER-913 geannuleerd (één ticket per update). SER-888 (Neryx) staat sinds 15 december 2026 op naam van Losseny [gecontroleerd in het portaal].

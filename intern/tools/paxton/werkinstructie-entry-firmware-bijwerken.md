# Werkinstructie: Paxton Entry-panelen bijwerken (firmware 2.18 tot en met de nieuwste), op afstand vanaf de Net2-server

**Stand:** 11 december 2026, versie 1. **Opgesteld door:** Claude, op verzoek van Losseny ("schrijf de werkinstructie"; "de focus
is dat dit reproduceerbaar moet zijn"). **Getest:** één keer, op de MY Sherpa (11 december 2026), één touchscreen-buitenpost
van 2.18.6912 naar 4.02.16916, vanaf een Net2-server met Windows 10 via TeamViewer. Wat niet getest is, staat erbij.

**Waarom dit bestand bestaat:** zodat een collega die er niet bij was dezelfde update kan doen, met dezelfde stappen,
controles en valkuilen. Het verloop op de Sherpa staat in het dossier:
[../../../klanten/my-sherpa/net2/plan-update-naar-v7.md](../../../klanten/my-sherpa/net2/plan-update-naar-v7.md) §2s en de bronnen van 11 december 2026.

**Waarom de update nodig kan zijn:** Paxton-support (11 december 2026): bij Net2 6.09 en nieuwer (ook v7) moeten de
Entry-toestellen minimaal op firmware **3.0 SR4** staan. Eerst Entry bijwerken, daarna Net2.

---

## 1. Wat je vooraf moet weten en hebben

| # | Wat | Hoe nagaan of regelen | Bron |
|---|---|---|---|
| V1 | **De installateurscode (engineer code) van Entry** | Zonder deze code kun je niet inloggen in de utility. Op een touchscreen-paneel: tandwiel rechtsonder, de code invoeren; opent het menu, dan klopt de code. Codes in de kluis, nooit in een bestand of bericht | Paxton 13:19; Sherpa 11 december 2026 |
| V2 | **De firmwareversie van elk toestel** | Op het paneel: tandwiel, code, **about** (staat bij "firmware version"). Een foto laten maken door iemand ter plaatse | Sherpa 11 december 2026 |
| V3 | **Alle Entry-toestellen**: buitenposten én binnenposten (monitoren) | Paxton: allemaal bijwerken. Tellen in de utility (Site Settings > Information: "Number of panels / monitors detected") en navragen ter plaatse; ook **reserve**toestellen | Paxton 13:19; Sherpa: 1 paneel in gebruik, 1 reserve, 0 monitoren |
| V4 | **Een Windows-pc in hetzelfde VLAN als de toestellen, met IPv6** | Paxton: bijwerken "altijd lokaal", in hetzelfde VLAN, via IPv6. Vanaf de Net2-server via TeamViewer telt als lokaal als de server in dat VLAN zit | Paxton 12:06 en 13:19 |
| V5 | **Maar één pc tegelijk ingelogd in de Entry-software** op het netwerk | De utility op andere pc's sluiten | Paxton 16:42 |
| V6 | **Iemand ter plaatse** bij de toestellen | Voor de controle na elke stap (oproep, tag) en bij problemen | Sherpa |
| V7 | **De installatiebestanden van de utility per stap** (Windows-versie) | Zie §2 en §3 | Paxton 09:36 |

**Risico** (Paxton, 09:36 en 12:06): een firmware-update kan mislukken; dan opnieuw proberen. Lukt dat niet, dan een factory
reset (alle instellingen weg) en opnieuw instellen; in het ergste geval vervangen. Daarom eerst §4 (vastleggen).

---

## 2. Het pad: welke stappen

Elke stap is verplicht ("Each upgrade is a hard stop jump"); begin bij het bereik waarin het toestel nu zit (Paxton, 09:36):

| Huidige firmware | Stappen |
|---|---|
| 2.14 tot en met 2.18 | 2.19 > 2.21 > 3.0 SR5 > 3.1 SR1 > de nieuwste |
| 2.19 | 2.21 > 3.0 SR5 > 3.1 SR1 > de nieuwste |
| 2.21 | 3.0 SR5 > 3.1 SR1 > de nieuwste |
| 3.0 SR5 | 3.1 SR1 > de nieuwste |
| 3.1 SR1 | de nieuwste |

**Per stap** installeer je de **utility van die versie** en werk je daarmee **alle** toestellen bij, vóór de volgende stap
(Paxton, 13:19). **Nooit downgraden**: een toestel van een nieuwe naar een (veel) oudere versie zetten kan het kapotmaken
(Paxton, 16:42).

**Op de Sherpa gebruikt** (bestandsnamen zoals gedownload; build van de utility tussen haakjes):

| Stap | Map | Utility-versie | Firmware op het paneel daarna |
|---|---|---|---|
| 1 | `Entry Configuration Utility v2.19 (2.19.8729.4626)` | 2.19.8729 | 2.19.8012 |
| 2 | `Entry Configuration Utility v2.21 (2.21.10516.0)` | 2.21 | [onbekend], niet afgelezen |
| 3 | `Entry Configuration Utility v3.0 SR5 (3.00.13323.0)` | 3.0 SR5 | [onbekend], niet afgelezen |
| 4 | `Entry Configuration Utility v3.1 SR1 (3.01.14106.5323)` | 3.1 SR1 | [onbekend], niet afgelezen |
| 5 | `Entry Configuration Utility v4.3 (4.03.17520.4075)` | 4.3 | **4.02.16916** |

Let op: het nummer van de utility en dat van de firmware verschillen (bijvoorbeeld utility 2.19.8729, firmware 2.19.8012).
Dat is gezien, niet uitgelegd door Paxton; de versie (2.19, 4.x) klopt wel.

---

## 3. De bestanden klaarzetten

1. **Downloadlinks** vraag je aan Paxton-support (support@paxton-benelux.com, +31 (0)76 3333 999) met de huidige
   firmwareversie; zij sturen per stap een link. De nieuwste staat op www.paxton.info/1907. De links van support bevatten een
   sleutel: niet in documentatie zetten.
2. **Download de Windows-versie.** Valkuil (Sherpa): via de Mac kwamen 3.1 SR1 en 4.3 binnen als `...-mac.zip.download`, een
   **afgebroken download van de Mac-versie**. Opnieuw downloaden en nakijken: een Windows-versie is een map met `Setup.exe`
   en een map `Support` (met o.a. `FirmwareRecovery.exe`; gebruik dat alleen op aanwijzing van Paxton).
3. **Overzetten** naar de pc van V4, bijvoorbeeld `C:\Users\<gebruiker>\Downloads\DZT\net2\EntryInstall\`. Via TeamViewer
   kan dat lang duren (Sherpa: overzetten via een gedeelde map op de kantoor-pc).
4. **Nakijken** in PowerShell (geen script, dus de execution policy speelt niet):

   ```powershell
   Get-ChildItem '<map>' -Recurse -Include Setup.exe | Get-AuthenticodeSignature | Select-Object Path, Status, @{n='Ondertekend door';e={$_.SignerCertificate.Subject}} | Format-List
   ```

   Goed: elk bestand **Status: Valid**, ondertekend door **Paxton Access Ltd** (of PAXTON ACCESS LIMITED).

---

## 4. Vóór de eerste stap: de huidige stand vastleggen

De utility kan de instellingen niet exporteren (trainer van Paxton, 10 december 2026); na een factory reset zijn ze weg. Leg
daarom vast, met schermafdrukken, in bijvoorbeeld `C:\DZT\Net2Migrate\screenshots\entry-voor\`:

1. **Inloggen in de bestaande utility** (startmenu: "Net2 Entry Configuration Utility"): kies de site (Sherpa: alleen
   **"Default"**) en voer de engineer code in.
   - Valkuil (Sherpa): een andere code die in de notities stond (vier cijfers) werd geweigerd: "The entered engineer code was
     incorrect". De code die op het paneel werkt (via het tandwiel) werkte wel. Niet vaak blijven proberen; of er een blokkade
     volgt: [onbekend].
   - Valkuil (Sherpa): het venster "Server Configuration Logon" (gebruiker "System engineer") is de inlog van **Net2**, niet
     van Entry. Dat wachtwoord is iets anders dan de engineer code.
2. **Per paneel** (in de boom: site > groep > Panels > naam [serienummer]) elk tabblad: **Information** (type, naam, groep,
   serienummer, welkomstbeeld), **Network** (IPv6, IPv4 statisch of niet, adres, masker, gateway, DNS), **Video**, **Sound**,
   **Operation** (taal, reader, serienummer van de Net2-controller, oproeptijd, deur-open-tijd, weergave), **SIP**
   (toestelnummer, status).
   - Valkuil: zet de muisaanwijzer niet op een veld; op de Sherpa viel een cijfer van het serienummer van de controller eronder.
3. **Op siteniveau** (klik op "Site - <naam>"): **Information**, **Security** (engineer code, site management),
   **SIP Account** (Basic en **Advanced**: server, poort, proxy) en **SIP Address Book** (knop **Export** voor een
   back-upbestand).
   - Valkuil (Sherpa): het adres van de SIP-server staat **niet** bij het paneel, maar hier, bij SIP Account.
4. **Het welkomstbeeld**: is het een eigen afbeelding (logo), zorg dan dat je het bestand hebt; het kan niet worden
   geëxporteerd. Op de Sherpa is het bestand niet gevonden [onbekend].
5. **Op het paneel**: foto van **about**.
6. Sluit alles met **Cancel**, nooit met Apply.

---

## 5. Per stap: de update

Herhaal voor elke stap van §2:

| # | Wat je doet | Wat je ziet als het goed gaat |
|---|---|---|
| S1 | Iemand ter plaatse waarschuwen: niet loskoppelen, stroom niet uit | — |
| S2 | De utility sluiten (ook op andere pc's, V5) | — |
| S3 | `Setup.exe` van de volgende versie: rechtsklik, **Als administrator uitvoeren**. Op de Sherpa is de nieuwe versie over de vorige heen geïnstalleerd; vraagt de installer iets onverwachts: eerst een schermafdruk en navragen | de installatie loopt zonder foutmelding |
| S4 | De utility starten; inloggen: site, engineer code | het beginscherm toont de nieuwe versie |
| S5 | Site Settings > **Information** | "Configuration utility version" = de nieuwe versie; **"N device(s) require a firmware update"** in rood, met de knop **Details...** |
| S6 | **Details...**: in het venster "Firmware update" **alleen het juiste toestel aanvinken** (op naam en serienummer). Bij een oudere utility die ook al bijgewerkte toestellen ziet: die **uitvinken** (nooit downgraden) | het juiste toestel staat aangevinkt |
| S7 | **Start update**; niet op Stop update klikken, de utility niet sluiten, de pc niet herstarten | achter het toestel: **"[Completed successfully]"** |
| S8 | Valkuil (Sherpa, bij 3.1 SR1): de melding kwam **pas later** binnen; eerst leek het mislukt en de instellingen leken weg. **Wachten en niet opnieuw starten**; daarna opnieuw kijken | na enige tijd "Completed successfully" en de instellingen terug |
| S9 | **Controle** (zie §6) | alles klopt |

Na de laatste stap toont Site Settings > Information: **"All devices are up to date"** met een groen vinkje.

---

## 6. Controle na elke stap

| # | Wie | Wat | Goed als |
|---|---|---|---|
| C1 | ter plaatse | Paneel: tandwiel, code, **about**; foto | firmware = de verwachte versie; IPv4 ongewijzigd; SIP status **registered** |
| C2 | ter plaatse | Een **oproep** ("TOUCH HERE TO CALL") | het gaat over waar het hoort; geluid en beeld |
| C3 | ter plaatse | De deur openen met een **tag** | de deur gaat open |
| C4 | ter plaatse | Startscherm (logo) en namenlijst ("abc") | zoals vóór de update |
| C5 | jij | In de utility de tabbladen van het paneel en de site vergelijken met §4 | gelijk |

Klopt iets niet: **niets aanpassen**, eerst een schermafdruk en de oorzaak uitzoeken (Paxton bellen). Terugzetten van
instellingen alleen met de schermafdrukken van §4.

**Nieuw na 4.x** (Sherpa): op het paneel het veld **"mobile status: Site not configured"**; in de utility het blok **"Paxton
Entry App"** met "Enable Paxton Entry App" aangevinkt. Op de Sherpa niet ingesteld en zo gelaten; of de klant de app wil, is
een aparte vraag.

---

## 7. Een tweede of reservetoestel (Paxton, 16:42)

- Staat het op een oudere versie dan de rest: niet de utility op de server terugzetten (dan moet je de nieuwe eerst
  verwijderen), maar bij voorkeur vanaf **een andere pc in hetzelfde VLAN** de stappen doen; met de utility op de server dicht.
- Een oudere utility ziet ook de al bijgewerkte toestellen: **alleen het juiste aanvinken; nooit downgraden.**
- **Nooit twee toestellen met hetzelfde IPv4-adres tegelijk op het netwerk** (Sherpa: het reservepaneel was een kopie, met
  hetzelfde vaste adres, en gaf "address conflict"). Entry werkt met IPv6; IPv4 is nodig voor SIP en de app. Tijdens het
  bijwerken: IPv4 op het reservetoestel uit, of een ander vrij adres; daarna terug en loskoppelen.
- Op de Sherpa: **nog niet uitgevoerd** (stand 11 december 2026); deze paragraaf is dus niet getest.

---

## 8. Wat nog niet is uitgezocht

- Hoe lang een stap duurt (niet gemeten).
- Of een oude utility (2.19) zonder problemen over een nieuwere heen geïnstalleerd kan worden (Paxton: eerst de nieuwe
  verwijderen).
- Of de utility of het paneel blokkeert na te veel verkeerde codes.
- Wat `FirmwareRecovery.exe` precies doet (alleen op aanwijzing van Paxton gebruiken).

## Bronnen

- De mails met Paxton-support: [mail/2026-12-10-updatepad-net2-vraag-en-antwoord-support.md](mail/2026-12-10-updatepad-net2-vraag-en-antwoord-support.md)
- Overzicht Paxton: [paxton.md](paxton.md)
- De Sherpa, 11 december 2026: [../../../klanten/my-sherpa/bronnen/2026-12-11-entry-instellingen-voor.md](../../../klanten/my-sherpa/bronnen/2026-12-11-entry-instellingen-voor.md),
  [../../../klanten/my-sherpa/bronnen/2026-12-11-entry-b1.md](../../../klanten/my-sherpa/bronnen/2026-12-11-entry-b1.md),
  [../../../klanten/my-sherpa/bronnen/2026-12-11-entry-b2-b4.md](../../../klanten/my-sherpa/bronnen/2026-12-11-entry-b2-b4.md),
  [../../../klanten/my-sherpa/bronnen/2026-12-11-whatsapp-entry-panelen-cto-en-dennie.md](../../../klanten/my-sherpa/bronnen/2026-12-11-whatsapp-entry-panelen-cto-en-dennie.md)

## Logboek

- **11 december 2026** (Losseny vroeg; Claude schreef): versie 1, op basis van de update op de MY Sherpa.
- **15 december 2026** (Claude): tweede keer gebruikt, voor het reservepaneel van de MY Sherpa (2.18 naar 4.02.16916, vanaf de oude server na het verwijderen van de utility 4.3 en het installeren van 2.19). Ervaring: met Net2 v7 belde het paneel op 2.19 wel maar ontgrendelde het de deur niet; na 4.3 wel ([bron](../../../klanten/my-sherpa/bronnen/2026-12-15-reservepaneel.md)).

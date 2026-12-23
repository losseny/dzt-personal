# Mail: Archiver NHG, aanvraag voor een nieuwe opnameserver (19 december 2026)

- **Wat het is:** door Dennie doorgestuurde aanvraag van NHG (Nationale Hypotheek Garantie, Utrecht) voor een nieuwe opnameserver, met zijn uitgangspunten voor de offerte, de leveranciers bij wie hij een prijs vroeg, een raming van de opslag en een voorstel voor de verdeling: Edwin de offerte en het contact met Cindy, Losseny de serverkeuze en de opslag, Jona de urenraming en de camera's
- **Van / aan / cc:** van Dennie Zaad (dennie@dztechnologies.nl); aan Jona, Losseny en Edwin; geen cc. Doorgestuurd: het antwoord van Dennie aan Cindy Stoker (NHG), woensdag 16 december 2026, 16:08, en de mail van Cindy Stoker aan Dennie, woensdag 16 december 2026, 14:15 (13:15 UTC)
- **Datum en tijd:** zaterdag 19 december 2026, 22:01 (21:01 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "Fwd: Archiver NHG", thread-id `1a2901c5b23c9e5b`
- **Bijlagen:** "NHG - specificaties huidige Archiver.png"; niet geopend
- **Verwant:** [de overdracht van Dennie, dezelfde avond](../../../intern/overleg/mail/2026-12-19-overdracht-21-december-tot-4-januari-dennie.md)
- **Vastgelegd door:** Claude, 21 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal mijn mails op"*)
- **Weggelaten:** de handtekening van Dennie (drie keer); de handtekening van Cindy Stoker na haar functie (logo, adres, telefoonnummer, e-mailadres, link naar sociale media) en de standaard disclaimer van NHG. Het adres en telefoonnummer van Cindy staan ook in de tekst van Dennie

## De mail (letterlijk)

Hoi Jona, Losseny en Edwin,

Hieronder de aanvraag van NHG (Nationale Hypotheek Garantie, Utrecht) voor
een nieuwe opnameserver. Cindy Stoker, hun Facility Manager, belde me op 16
december en stuurde de specificaties van hun huidige systeem mee (bijlage).
Ik heb haar gezegd dat we ermee aan de slag gaan. Willen jullie dit maandag
inchecken, opvolgen en oppakken?

Wat ze nu hebben
- Een Security Center Archiver van Genetec (via Videoguard,
VG-V2-ARCHSTD4B), 1U
- Intel Xeon Silver 4208, 16 GB RAM, 2 × 240 GB SSD, Windows 10 Pro
- 4 × 2 TB SATA in RAID 5, ongeveer 5,4 TB netto
- 9 camera's van 2 MP, H.264, volle resolutie, 12 fps, 30 dagen continu
opnemen

Wat we aanbieden
- Een nieuwe opnameserver met Milestone XProtect, door ons geïnstalleerd,
ingericht en overgedragen.
- Ik ga uit van 10 camera's; de lijst van Cindy noemt er 9. Check bij haar
hoeveel het er worden, welke camera's er hangen (merk en type, zodat we
zeker weten dat ze in Milestone werken) en waar de server komt te staan.
- Milestone-licenties (basislicentie en cameralicenties) tegen MSRP, de
adviesprijs van Milestone.
- De server tegen inkoopprijs, met onze opslag erop.
- Uren tegen € 145 per uur. Maak een inschatting van alle uren
(voorbereiding, installatie, inrichten, overdracht) en check elkaars
inschatting. Liever een paar uur te veel dan te weinig.
- Eén all-in prijs, met daarin 3 jaar DZT Care (die mogen ze per jaar
betalen) en 3 jaar Milestone Care Plus.
- Zoek vooraf in de kennisbank op "Offertestandaard" en houd je daaraan,
bijvoorbeeld voor de reactietijden per Care-niveau.

De offerte maken
- Edwin en Losseny kunnen de offerte via de DZT-koppeling in Claude maken
(offerte_opstellen). Dat mag, zolang er genoeg uren in zitten. Jona, lever
jouw deel aan hen aan.
- NHG staat nog niet als klant in het portaal. Maak eerst de klant aan:
NHG, WTC Stadsplateau 13, 3521 AZ Utrecht, contactpersoon Cindy Stoker (
cindy.stoker@nhg.nl, 06 86889983).
- Is het concept klaar, laat het dan door een van jullie nalezen en stuur
mij een seintje voordat het naar Cindy gaat.

Bij wie ik een prijs heb gevraagd (16 en 17 december)
Ik vroeg om een Dell PowerEdge R260 of een gelijkwaardige server van HPE of
Lenovo: 1U met rails, 16 GB RAM, 2 SSD's in RAID 1 voor Windows
(bijvoorbeeld BOSS), 2 × 12 TB in RAID 1 voor de opnames, 3 jaar on-site
garantie, de Windows-licentie apart geprijsd.
1. Dutch IT Supplier, Joerie van der Meulen (joerie@dutch-it-supplier.com,
06 43954732). Hij adviseert een HPE DL20 Gen11, die weinig diep is en
makkelijk in het rack past. Mijn antwoorden op zijn vragen: 4 cores is
genoeg, geen redundante voeding, 1 Gb RJ45 is prima, iLO 3 jaar, Windows 11
Pro is prima, levering in februari of maart, besluit in januari. Zijn prijs
komt "maandag denk ik".
2. Senetic, Ross Fingland (Ross.Fingland@senetic.com): offerte in de maak,
referentie S00373939.
3. HAWC, Xavier Van Goethem (xvg@hawc.be): aangevraagd op 16 december,
nagevraagd op 17 december, nog geen antwoord.
4. EET, Paul Teulings (p.teulings@eetgroup.be): nog geen antwoord.
5. Dell (contactdellnl@dell.com): alleen een automatisch antwoord; die
mailbox wordt niet gelezen. Bel Dell, of laat deze vallen.

De antwoorden komen bij mij binnen. Edwin, wil jij de vier leveranciers
maandag vragen hun offerte naar jou te sturen, met mij in cc?

De opslag (raming)
Bij gemiddeld 2,5 Mbit/s per camera: 10 × 2,5 Mbit/s = 25 Mbit/s, ongeveer
270 GB per dag, dus ongeveer 8,1 TB voor 30 dagen (met 9 camera's 7,3 TB),
zonder marge. 2 × 12 TB in RAID 1 geeft 12 TB netto, in Windows ongeveer
10,9 TB. Losseny, check of dat genoeg marge geeft bij de echte bitrate van
hun camera's.

Planning
- Cindy wacht op ons. Laat haar deze week weten dat jullie het oppakken en
wanneer ze de offerte kan verwachten.
- Het besluit valt in januari, de levering in februari of maart.

Voorstel voor de verdeling: Edwin de offerte en het contact met Cindy,
Losseny de serverkeuze en de opslag, Jona de urenraming en de camera's.
Laat maandag even weten of dat zo werkt.

---------- Doorgestuurd bericht ---------
Van: Dennie Zaad <dennie@dztechnologies.nl>
Datum: Wed, 16 Dec 2026 16:08:03 +0100
Onderwerp: Re: Archiver NHG
Aan: Cindy Stoker <cindy.stoker@nhg.nl>

Hey CIndy,

Bedankt voor je e-mail en je telefoontje.
Wij gaan hiermee aan de slag en komen zsm bij je terug!

Fijne dag toegewenst!

---------- Doorgestuurd bericht ---------
Van: Cindy Stoker <cindy.stoker@nhg.nl>
Datum: Wed, 16 Dec 2026 13:15:03 +0000
Onderwerp: Archiver NHG
Aan: "dennie@dztechnologies.nl" <dennie@dztechnologies.nl>

Hi Dennie,

Wij hebben elkaar zojuist telefonisch gesproken over de archiver, ik heb
onderstaande specificaties uit onze oude offerte gehaald, heb jij hiermee
voldoende informatie?

Mochten er nog vragen zijn dan verneem ik dat graag.

Met vriendelijke groet,

Cindy Stoker
Facility Manager

## Vervolg: drie antwoorden op 21 december 2026 (Edwin, Jona, Edwin)

- **Gmail:** onderwerp "Re: Archiver NHG", thread-id `1a2901c5b23c9e5b`
- **Bijlagen:** geen
- **Vastgelegd door:** Claude, 23 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal eerst mijn mails op"*)
- **Weggelaten:** de handtekeningen van Edwin en Jona en in elk antwoord de citaten van de eerdere berichten (staan hierboven)

### Edwin, 21 december 2026, 14:08 (13:08 UTC) (aan Dennie, cc Jona en Losseny; bericht `1a298b86a0eb7ce0`)

Gents,

Acties zijn duidelijk voor mij.

Gedaan: Klant in portal gemaakt (id 608)

Ik ga Cindy zo mailen (met jullie in cc) om aan te geven dat we het in gang
hebben gezet en dat we graag iets meer weten over de camera's.

Ik zal aan de leveranciers waar ik nog geen antwoord van heb gezien vragen
of ze het antwoord ook aan mij sturen.
Ik zou Dell direct laten zitten; we zouden de juiste prijs van Dutch IT
Supplier moeten krijgen voor de Dell. Zij raden echter de HPE Dl20 Gen 11
aan vanwege minimale diepte.

Groeten,
Edwin

### Jona, 21 december 2026, 14:58 (13:58 UTC) (aan Edwin, cc Dennie en Losseny; bericht `1a298e5790dc9f5a`)

Hoi Edwin,

Ik pak de urenraming en de camera's op. De raming kan ik pas maken als
duidelijk is wat NHG precies wil. Laat je het weten zodra Cindy heeft
gereageerd?

### Edwin, 21 december 2026, 14:59 (13:59 UTC) (aan Jona, cc Dennie en Losseny; bericht `1a298e633ffd31d4`)

Prima.

Doe ik.

# Mail: veilige toegang via 4G tijdens servermigraties (17 december 2026)

- **Wat het is:** Dennie legt een idee voor en vraagt welke risico's Losseny en Jona zien
- **Van / aan / cc:** van Dennie; aan Losseny en Jona; geen cc
- **Datum en tijd:** donderdag 17 december 2026, 13:57 (12:57 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "Veilige toegang via 4G tijdens servermigraties – wat denken jullie?", thread-id `1a2841496f901302`
- **Bijlagen:** geen; een link naar een USB-dongle (2E PowerLink MiFi 1), niet geopend
- **Opgehaald door:** Claude, 17 december 2026, op verzoek van Losseny (*"haal mijn mails van deze week op"*)
- **Weggelaten:** handtekeningen en geciteerde eerdere mails
- **Waarom het hier staat:** Dennie vraagt een mening van Losseny; raakt ook SER-907 (RustDesk op klantsystemen)

## De mail (letterlijk)

Hoi Losseny en Jona,

Wat vinden jullie van het idee om bij een servermigratie tijdelijk een 4G-router met eigen simkaart mee te leveren? Dan kunnen we op afstand bij de server als het netwerk van de klant nog niet werkt of als de server na een herstart niet meer opkomt.

Ik kwam deze USB-dongle <https://2e-world.com/en/wi-fi-6-in-your-pocket-a-review-of-the-2e-powerlink-mifi-1-4g-usb-router/?l=nl> tegen. Omdat veiligheid voor mij vooropstaat, denk ik nu aan een losse router zoals de Teltonika RUT241, alleen aangesloten op de aparte beheerpoort van de server (iDRAC of iLO).

De router zou zelf een VPN-verbinding naar ons opzetten. Alleen de betrokken collega’s krijgen na akkoord van de klant tijdelijk toegang via MFA. We loggen de sessies en laten de toegang na de afgesproken migratieperiode automatisch vervallen.

Zouden jullie dit veilig genoeg vinden om bij klanten in te zetten? Ik hoor vooral graag welke risico’s jullie nog zien, hoe we voorkomen dat iemand via de server verder het klantnetwerk in kan en of dit met onze huidige servers haalbaar is. Hoe zouden jullie het aanpakken?

Groet,
Dennie

## Vervolg: Dennie, 19 december 2026, 10:12 (09:12 UTC) (aan Losseny, cc Jona; bericht `1a28d931efc0e170`)

- **Wat het is:** het antwoord van Dennie op de mail van Losseny van 17 december 2026, 20:40. Dennie schreef zijn antwoorden na "D:" tussen de geciteerde alinea's van Losseny. Hieronder letterlijk, met de citaten van Losseny (met ">") zodat het leesbaar blijft
- **Gmail:** onderwerp "Re: Veilige toegang via 4G tijdens servermigraties – wat denken jullie?", thread-id `1a2841496f901302`
- **Verwant:** [het concept van het antwoord van Losseny](../teamviewer/concept-antwoord-dennie-4g-router.md)
- **Vastgelegd door:** Claude, 21 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal mijn mails op"*)
- **Weggelaten:** de handtekening van Dennie en het citaat van de eerste mail van Dennie (staat hierboven)

Hey,

Zie bij D:

Op do 17 dec 2026, 20:40 schreef Losseny Diaby <losseny@dztechnologies.nl>:

> Hallo Dennie en Jona,
>
> Een eigen 4G-router bij een migratie vind ik een goed idee. Ik zou hem wel
> koppelen aan wat we al hebben, want akkoord van de klant, toegang die
> vanzelf vervalt en een opname van de sessie zijn al gebouwd in Neryx. Ik
> weet alleen niet of dat bij klanten ook al aanstaat. Weten jullie dat?

D: Nee klanten hebben zit nog niet. We zouden ook de neryx box een 5G
module kunnen geven ofzo?

> Hoe ik het zou opbouwen
> De router maakt verbinding met onze eigen VPN, waar standaard alles
> dichtstaat. Alleen één vaste computer op kantoor mag bij de beheerpoort van
> die server. De engineer komt via Neryx op die computer. Daar geeft de klant
> eerst akkoord, vervalt de toegang na 60 minuten en wordt de sessie
> opgenomen. Zo gaat niemand rechtstreeks vanaf een eigen laptop naar de
> server van de klant. In Neryx is dit nu gemaakt voor het overnemen van een
> scherm, dus we moeten nog testen of het voor de beheerpoort ook goed werkt.

D: Eens en bij storing mogen we er wel automatisch bij tot het opgelost is.

> De risico's
> Wie bij de beheerpoort kan, heeft de hele server in handen. Via de router
> zelf kan iemand niet verder het netwerk in als alleen de beheerpoort erop
> zit en de wifi uitstaat. De interne koppeling tussen de beheerpoort en
> Windows zetten we ook uit. Wat overblijft is het scherm van de server.
> Daarmee zit je echt op de server en dat is niet helemaal dicht te zetten.
> Daarom zou ik een account gebruiken dat geen rechten heeft op andere
> systemen van de klant en alles opnemen. De router moet voor elke klus zijn
> bijgewerkt, want dit jaar zijn er meerdere lekken gevonden in de software
> van Teltonika. MFA staat er standaard uit, dus die moeten we zelf aanzetten.

D: jup MFA naar router, MFA naar neryx MFA naar server.

> Kan het met onze servers
> Niet overal. Henz heeft een beheerpoort, al hangt die nu in het netwerk
> van de klant. In Putten staat een Dell R240, waar het waarschijnlijk ook
> kan. Bij KNHS is de server virtueel en op de Sherpa staat een NUC, dus daar
> werkt het niet. Voor het scherm op afstand is bij Dell en HP ook een
> betaalde licentie nodig. Bij een nieuwe server moeten we die meteen
> meebestellen. Verder moeten we vooraf meten of er 4G-bereik is op de plek
> waar de server staat.
>
> Eerst testen
> Ik zou eerst op kantoor testen met een RUT241, want ik weet nog niet zeker
> of die goed met onze VPN werkt. Daarna lijkt Evos me een goede eerste klus.
> Daar is afgesproken dat Inter de 4G-router regelt en onze nazorg kan alleen
> met toegang op afstand. Dennie, wil je daar hun router gebruiken of stellen
> we onze eigen voor? Jona, jij leidt dat project, hoe kijk jij ernaar?

D: Uiteindelijk willen we daar neryx neergooien als t ff mee zit, eigen
permamente toegang via onze 4g gaan ze niet akkpprd mee daar.

> Groet,
> Losseny

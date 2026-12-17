# Concept: antwoord aan Dennie en Jona over de 4G-router bij servermigraties

- **Wat het is:** concept, opgesteld door Claude. **Verstuurd** op 17 december 2026 aan Dennie en Jona (bericht `1a28584c0a50aeb8`), na akkoord van Losseny: *"ja verstuur hem, en dan de volgende mail"*.
- **Aan:** Dennie en Jona
- **Reageert op:** thread-id `1a2841496f901302` ([mail](../mail/2026-12-17-4g-toegang-bij-servermigraties-dennie.md))
- **Gezegd door Losseny, 17 december 2026,** over de opbouw en eerst testen op kantoor en dan Evos: *"ja eens met allebei, maak het concept"*
- **Onderbouwing:** [voorstel-toegang-op-afstand.md](voorstel-toegang-op-afstand.md) §5
- **Versie 2:** of akkoord, 60 minuten en opname in Neryx bij klanten aanstaan, is een vraag geworden. Losseny: *"die controle kan als vraag in de mail, want ik weet het niet"*

## Versie 2 (verstuurd, letterlijk)

Hallo Dennie en Jona,

Een eigen 4G-router bij een migratie vind ik een goed idee. Ik zou hem wel koppelen aan wat we al hebben, want akkoord van de klant, toegang die vanzelf vervalt en een opname van de sessie zijn al gebouwd in Neryx. Ik weet alleen niet of dat bij klanten ook al aanstaat. Weten jullie dat?

Hoe ik het zou opbouwen
De router maakt verbinding met onze eigen VPN, waar standaard alles dichtstaat. Alleen één vaste computer op kantoor mag bij de beheerpoort van die server. De engineer komt via Neryx op die computer. Daar geeft de klant eerst akkoord, vervalt de toegang na 60 minuten en wordt de sessie opgenomen. Zo gaat niemand rechtstreeks vanaf een eigen laptop naar de server van de klant. In Neryx is dit nu gemaakt voor het overnemen van een scherm, dus we moeten nog testen of het voor de beheerpoort ook goed werkt.

De risico's
Wie bij de beheerpoort kan, heeft de hele server in handen. Via de router zelf kan iemand niet verder het netwerk in als alleen de beheerpoort erop zit en de wifi uitstaat. De interne koppeling tussen de beheerpoort en Windows zetten we ook uit. Wat overblijft is het scherm van de server. Daarmee zit je echt op de server en dat is niet helemaal dicht te zetten. Daarom zou ik een account gebruiken dat geen rechten heeft op andere systemen van de klant en alles opnemen. De router moet voor elke klus zijn bijgewerkt, want dit jaar zijn er meerdere lekken gevonden in de software van Teltonika. MFA staat er standaard uit, dus die moeten we zelf aanzetten.

Kan het met onze servers
Niet overal. Henz heeft een beheerpoort, al hangt die nu in het netwerk van de klant. In Putten staat een Dell R240, waar het waarschijnlijk ook kan. Bij KNHS is de server virtueel en op de Sherpa staat een NUC, dus daar werkt het niet. Voor het scherm op afstand is bij Dell en HP ook een betaalde licentie nodig. Bij een nieuwe server moeten we die meteen meebestellen. Verder moeten we vooraf meten of er 4G-bereik is op de plek waar de server staat.

Eerst testen
Ik zou eerst op kantoor testen met een RUT241, want ik weet nog niet zeker of die goed met onze VPN werkt. Daarna lijkt Evos me een goede eerste klus. Daar is afgesproken dat Inter de 4G-router regelt en onze nazorg kan alleen met toegang op afstand. Dennie, wil je daar hun router gebruiken of stellen we onze eigen voor? Jona, jij leidt dat project, hoe kijk jij ernaar?

Groet,
Losseny

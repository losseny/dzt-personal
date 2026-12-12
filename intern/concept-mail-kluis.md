# Concept: mail over de kluis (wachtwoorden en geheimen)

- **Wat het is:** concept van een mail van Losseny over één kluis voor DZT, tegelijk de reactie op het voorstel van Jona
  over Bitwarden (4 december 2026), die Losseny op 5 december 2026 toezegde.
- **Gebaseerd op:** [punten-mail-kluis.md](punten-mail-kluis.md) en [klantdocumentatie-bespreking.md](klantdocumentatie-bespreking.md)
  §3e tot en met §3i.
- **Aan wie en waar** (voorstel Claude, niet besloten): als antwoord in de thread van Jona ("Concept voorstel Bitwarden
  self-hosted (test DZT-portaalkoppeling)", thread-id `1a241b54276a17c7`), aan Jona en Dennie. Zo komen de reactie aan
  Jona en de vragen aan Dennie bij elkaar.
- **Opgesteld door:** Claude, 12 december 2026, op verzoek van Losseny (*"laten we de mail over de kluis opstellen"*).
- **Stand:** versie 2, 12 december 2026; niet in Gmail, niet verstuurd.
- **Opmerking Losseny op versie 1** (12 december 2026): *"nee dit klinkt meer als ik die een voorstel doe. das niet de
  bedoeling. ik reageer op de mail jona en dennie met wat we hier hebben onderzocht en dingen ik heb gevonden dat misschien
  ff over nagedacht moet zoals de vpn gedeelte. ook is het probleem eigenlijk bekend dus hoef je dat nog een keer te
  benoemen. eerste zin is ook over bodig."* Versie 2 is herschreven als reactie met bevindingen en aandachtspunten, zonder
  eigen voorstel, zonder het probleem en zonder de eerste zin.

---

**Aan:** Jona, Dennie
**Onderwerp:** Re: Concept voorstel Bitwarden self-hosted (test DZT-portaalkoppeling)

Hoi Jona en Dennie,

Ik heb het voorstel van Jona en de reactie van Dennie naast elkaar gelegd en een paar dingen uitgezocht. Hieronder wat ik
vond en waar we volgens mij nog even over moeten nadenken. De bedragen komen van de website van Bitwarden (12 december,
in USD, exclusief btw); de certificaten zijn wat Bitwarden zelf opgeeft.

**1. VPN en delen met installateurs**

Alleen toegang via VPN werkt voor ons team, maar niet als we een wachtwoord willen delen met een installateur of klant.
Een Send-link van Bitwarden wijst naar de server zelf; zonder VPN kan de ontvanger daar niet bij. Dan moet de server
(of alleen Send) op internet staan, of we gebruiken de cloud van Bitwarden, of het portaal toont het wachtwoord (zie
punt 5).

**2. Cloud of zelf hosten**

- De licentie is hetzelfde: Enterprise $6 per gebruiker per maand, of we nu zelf hosten of niet. Zelf hosten kan alleen
  met Enterprise. Teams ($4) is alleen cloud.
- Bitwarden heeft een cloud in de EU. Volgens Bitwarden zelf zijn ze ISO 27001-gecertificeerd, hebben ze een SOC 2 Type
  II-rapport en is er een verwerkersovereenkomst.
- Het voordeel van zelf hosten is vooral dat de gegevens bij ons staan. De kluis is end-to-end versleuteld, dus ook in
  de cloud kan Bitwarden de inhoud niet lezen.
- Zelf hosten kan ook bij een provider zoals Hetzner, of op dezelfde manier als Neryx (op kantoor, beheer via Headscale).

**3. Toegang per klus**

Iemand tijdelijk toegang geven die vanzelf vervalt, heb ik in Bitwarden niet als functie gevonden. Het kan wel via de
Public API (Teams en Enterprise, ook zelf gehost): iemand in een collectie zetten en er na de klus weer uithalen. Dat zou
het portaal kunnen doen.

**4. Wie wat opende en vorige waarden**

- De event logs (Teams en Enterprise) leggen vast wie een wachtwoord bekeek of kopieerde.
- Bitwarden bewaart alleen de laatste 5 wachtwoorden van een login, niet de vorige waarden van andere velden of notities.
  Secrets Manager bewaart wel elke vorige waarde.

**5. Koppeling met het portaal**

Ik zie twee manieren, allebei zo dat het portaal alleen bij de gedeelde wachtwoorden kan en nooit bij de interne:

- het portaal maakt een Send-link aan voor de klus (de server moet dan op internet staan);
- het portaal leest via Secrets Manager (alleen lezen, per klant een project) en toont het wachtwoord tijdens de klus.
  Dan hoeft alleen het portaal op internet en kan de kluis achter de VPN blijven.

Over Secrets Manager zelf gehost spreken de pagina's van Bitwarden elkaar tegen: de FAQ zegt dat het kan met Enterprise,
een andere pagina zegt "Coming Soon". Dat zou ik navragen bij Bitwarden, samen met de afrekening die in het voorstel al
open stond.

**6. Neryx**

Secrets Manager zou ook voor Neryx kunnen: de server haalt zijn geheimen dan zelf op, in plaats van ze met de hand in de
`.env` te zetten. Neryx gebruikt nu al de collectie Neryx in Bitwarden.

**7. In het portaal**

- Een partner kan nu in Documentatie een wachtwoord laten tonen. Dennie, is dat zo bedoeld?
- De datasheets van klanten bevatten meestal IP-adressen. Die zouden ook in Bitwarden kunnen, zodat ze niet in Drive staan.

**Nog een vraag, Dennie:** eist een klant (bijvoorbeeld in een tender) dat de gegevens bij DZT zelf blijven? Dat
bepaalt of de cloud een optie is.

Groet,
Losseny

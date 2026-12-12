# Concept: mail over de kluis (wachtwoorden en geheimen)

- **Wat het is:** concept van een mail van Losseny over één kluis voor DZT, tegelijk de reactie op het voorstel van Jona
  over Bitwarden (4 december 2026), die Losseny op 5 december 2026 toezegde.
- **Gebaseerd op:** [punten-mail-kluis.md](punten-mail-kluis.md) en [klantdocumentatie-bespreking.md](klantdocumentatie-bespreking.md)
  §3e tot en met §3i.
- **Aan wie en waar** (voorstel Claude, niet besloten): als antwoord in de thread van Jona ("Concept voorstel Bitwarden
  self-hosted (test DZT-portaalkoppeling)", thread-id `1a241b54276a17c7`), aan Jona en Dennie. Zo komen de reactie aan
  Jona en de vragen aan Dennie bij elkaar.
- **Opgesteld door:** Claude, 12 december 2026, op verzoek van Losseny (*"laten we de mail over de kluis opstellen"*).
- **Stand:** versie 4, 12 december 2026; niet in Gmail, niet verstuurd.
- **Versie 4** (12 december 2026): drie punten aangepast na een test met de skill `schrijf-mail` (zin over datasheets en Neryx, detail over Secrets Manager, open vraag aan het eind); Losseny: *"pas die drie dingen aan in de mail"*.
- **Opmerkingen Losseny op versie 2** (12 december 2026): opening raar want het is een reactie; te "AI-erig"; het
  standpunt toevoegen: *"We delen wachtwoorden en dat moet veilig, de huidige manier met de kluis is een mooi begin, maar wat
  ik het lieft wil is geen eigen kluis dingen maken, puur omdat het niet veilig genoeg is. geheimen en secrets zijn dingen
  die je door proffesionals of een proffesionelere software wilt laten beheren."*; punt 1, 2, 3, 6 en 7 combineren met meer
  context; punt 4 combineren met 5, met meer context.
- **Gebruikt als voorbeeld voor toon en inhoud:** de eigen mails van Losseny van 27 november 2026 ("Wachtwoordbeheer" aan
  Jona; "Re: Bitwarden in de documentatie van het portaal: opzet en vraag" aan Dennie, thread `1a21c7f62a0a7170`), van
  5 december 2026 ("Re: Monk modus en Planning") en van 6 december 2026 ("Re: Monitoringmeldingen: wie pakt ze op?").
- **Opmerking Losseny op versie 1** (12 december 2026): *"nee dit klinkt meer als ik die een voorstel doe. das niet de
  bedoeling. ik reageer op de mail jona en dennie met wat we hier hebben onderzocht en dingen ik heb gevonden dat misschien
  ff over nagedacht moet zoals de vpn gedeelte. ook is het probleem eigenlijk bekend dus hoef je dat nog een keer te
  benoemen. eerste zin is ook over bodig."* Versie 2 is herschreven als reactie met bevindingen en aandachtspunten, zonder
  eigen voorstel, zonder het probleem en zonder de eerste zin.

---

**Aan:** Jona, Dennie
**Onderwerp:** Re: Concept voorstel Bitwarden self-hosted (test DZT-portaalkoppeling)

Hey,

We delen wachtwoorden met klanten en installateurs. Dat moet veilig. De kluis in het portaal is een mooi begin, maar het
liefst bouwen we geen eigen kluis. Wachtwoorden en secrets wil je laten beheren door software die daarvoor gemaakt is en
door mensen die daar dagelijks mee bezig zijn. Die kunnen dat beter en veiliger dan wij, ook met AI erbij. Security moet je
in één keer goed doen.

Bitwarden en waar we het draaien
In het voorstel is de kluis alleen via VPN bereikbaar. Voor ons team werkt dat, maar niet voor een installateur of klant
aan wie we een wachtwoord sturen. Een Send-link wijst naar onze eigen server; zonder VPN kan hij daar niet bij. Dan moet
de server toch op internet, of we kiezen de cloud van Bitwarden.

Wat ik over de cloud heb gevonden: de licentie is dezelfde als bij zelf hosten (Enterprise, $6 per gebruiker per maand).
Er is een EU-regio. Volgens Bitwarden zelf hebben ze ISO 27001, een SOC 2-rapport en een verwerkersovereenkomst. De
kluis is end-to-end versleuteld, dus ook in de cloud kunnen zij de inhoud niet lezen. Hosten we zelf, op kantoor zoals
Neryx of bij een provider als Hetzner, dan blijven de gegevens bij ons, maar doen wij de updates, certificaten en back-ups.
Dat is precies het stuk dat ik liever bij een professionele partij leg.

Wat Bitwarden niet vanzelf doet, is toegang per klus: iemand tijdelijk toegang geven die na de klus weer vervalt. Dat kan
wel via de Public API, door iemand in een collectie te zetten en er na de klus weer uit te halen. Dat zou het portaal
kunnen doen. Dennie, nu kan een partner in Documentatie zelf een wachtwoord laten tonen. Is dat zo bedoeld? Ik zou dat
alleen in overleg en per klus willen.

De IP-adressen uit de datasheets van klanten kunnen er ook in. Dan staan ze niet meer in Drive, waar ze volgens het
kennisartikel ook niet horen. Hetzelfde geldt voor de geheimen van Neryx: die worden nu met de hand in de .env op de server
gezet. Met Secrets Manager haalt de server ze zelf op en hoeft niemand ze meer te kopiëren.

De koppeling met het portaal
Dennie, op 27 november noemde jij Secrets Manager al als voorkeur: het portaal leest met een eigen account dat alleen mag
lezen, per klant een project. Dat sluit hier goed op aan. Het portaal komt dan alleen bij de wachtwoorden die we delen,
niet bij de interne. De kluis zelf kan achter de VPN blijven, omdat alleen het portaal op internet hoeft. De andere
manier is dat het portaal een Send-link maakt, maar dan moet de Bitwarden-server wel op internet.

Secrets Manager lost ook een deel van de geschiedenis op. De gewone kluis bewaart alleen de laatste 5 wachtwoorden van een
login; Secrets Manager bewaart elke vorige waarde. Wie wat bekeek of kopieerde, staat in de event logs van Bitwarden.

Wel nog navragen bij Bitwarden: of Secrets Manager zelf gehost al kan. Dat is op hun site nog niet duidelijk. De
afrekening stond in het voorstel ook al open.

Dennie, eist een klant (bijvoorbeeld in een tender) dat de gegevens bij ons zelf blijven? Dan valt de cloud af.

Wat vinden jullie?

Groet,
Losseny

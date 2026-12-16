# Concept: mail over de kluis (wachtwoorden en geheimen)

- **Wat het is:** concept van een mail van Losseny over één kluis voor DZT, tegelijk de reactie op het voorstel van Jona
  over Bitwarden (4 december 2026), die Losseny op 5 december 2026 toezegde.
- **Gebaseerd op:** [punten-mail-kluis.md](punten-mail-kluis.md) en [onderzoek-bitwarden-en-passbolt.md](onderzoek-bitwarden-en-passbolt.md)
  §3e tot en met §3i.
- **Aan wie en waar** (voorstel Claude, niet besloten): als antwoord in de thread van Jona ("Concept voorstel Bitwarden
  self-hosted (test DZT-portaalkoppeling)", thread-id `1a241b54276a17c7`), aan Jona en Dennie. Zo komen de reactie aan
  Jona en de vragen aan Dennie bij elkaar.
- **Opgesteld door:** Claude, 12 december 2026, op verzoek van Losseny (*"laten we de mail over de kluis opstellen"*).
- **Verstuurd** door Claude op verzoek van Losseny (*"verstuur de kluis mail ook"*), zaterdag 12 december 2026 (bericht `1a26ac0f8ad872ff`, thread `1a241b54276a17c7`, aan Jona en Dennie), versie 7. Daarmee is ook de toezegging van 5 december 2026 aan Jona ingelost.
- **Versie 7** (12 december 2026, na het nalopen): "De licentie is daar hetzelfde als bij zelf hosten", zonder bedrag. Bijgewerkt in Gmail (zelfde concept-id).
- **Stand:** versie 6, 12 december 2026. Losseny: *"dit is heel erg goed"*. **Als concept in Gmail gezet** door Claude, 12 december 2026, als antwoord in de thread `1a241b54276a17c7`, aan Jona en Dennie, concept-id `r-1838835264336593675`. Niet verstuurd; versturen doet Losseny.
- **Opmerkingen Losseny op versie 5** (12 december 2026): de alinea over de kluis van het portaal en de cloud *"komt ook echt
  random uit het niets"*; *"wat ik wil is de wachtwoorden op bitwarden zetten en dan de kluis vervangen met bitwarden en
  bitwarden secrets manager [...] en ik wil dat die wachtwoorden te zien zijn op het portaal [...] maakt de vpn in principe
  niet uit want dat is alleen voor bitwarden voor ons. maar we gebruiken toch secrets manager voor het portaal en neryx
  toch? OOk benoemen dat dit gelijk goed is voor onze iso 27001 certifercering"*; *"je komt ook opeens uit het niets met
  fase 2"*.
- **Keuze Claude** (gevraagd door Losseny, niet voor in de mail): voor het portaal **Secrets Manager**, niet de gewone
  kluis. Secrets Manager is gemaakt om door software gelezen te worden (machine-account, alleen lezen, per klant een
  project, elke vorige waarde bewaard). De gewone kluis kan het portaal alleen openen met de CLI en het masterwachtwoord op
  de server; dat raadde Dennie zelf af op 27 november 2026. Het team gebruikt de gewone kluis (Password Manager).
- **Opmerking Losseny op versie 4** (12 december 2026): *"het voelt nog niet echt als een reactie op jona zijn voortstel
  vind je niet?? ook is hey niet gepast hier hallo Dennie en jona"*. Versie 5 volgt de onderdelen van het voorstel
  (zelf hosten op Proxmox met NAS, toegang via VPN, fase 2 met Secrets Manager) en de reactie van Dennie van
  6 december 2026 (VM in plaats van NAS).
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

Hallo Dennie en Jona,

Jona, je voorstel is een goede basis. Dat Bitwarden zowel 1Password als de kluis van het portaal vervangt, is precies wat
ik wil. Ik heb er nog een paar dingen bij uitgezocht.

Hoe ik het voor me zie
Het team gebruikt de gewone Bitwarden-kluis, voor onze eigen wachtwoorden. Het portaal en Neryx gebruiken Secrets Manager.
De wachtwoorden die we met klanten en installateurs delen, staan dan in Secrets Manager, per klant een project. Ze zijn
te zien in het portaal, zoals nu met de kluis van het portaal. Dit is wat je in fase 2 van het voorstel beschrijft. Het
sluit aan op wat Dennie op 27 november als voorkeur noemde: het portaal leest met een eigen account dat alleen mag lezen.

Daardoor maakt de VPN uit het voorstel in principe niet uit. Alleen het team logt in op Bitwarden zelf; dat kan via de
VPN. Een klant of installateur ziet het wachtwoord in het portaal en hoeft nooit bij Bitwarden te komen.

Een paar dingen die erbij horen:
- Bitwarden geeft niet vanzelf toegang per klus, die na de klus weer vervalt. Dat moet het portaal regelen. Dennie, nu
  kan een partner in Documentatie zelf een wachtwoord laten tonen. Is dat zo bedoeld? Ik zou dat alleen in overleg en per
  klus willen.
- De IP-adressen uit de datasheets van klanten kunnen ook in Secrets Manager. Dan staan ze niet meer in Drive, waar ze
  volgens het kennisartikel ook niet horen.
- Neryx haalt zijn geheimen dan zelf op, in plaats van dat we ze met de hand in de .env op de server zetten.

ISO 27001
Dit helpt ook gelijk voor de certificering. Alle wachtwoorden en secrets staan op één plek, in software die daarvoor
gemaakt is, in plaats van in een kluis die we zelf hebben gebouwd. Toegang is per persoon en per project in te stellen.
Bitwarden legt vast wie wat bekeek of kopieerde. Secrets Manager bewaart elke vorige waarde. Volgens Bitwarden zelf
zijn ze ook zelf ISO 27001-gecertificeerd.

Nog uitzoeken
Of Secrets Manager zelf gehost al kan, is op de site van Bitwarden nog niet duidelijk. Dat zou ik bij de besluitpunten
navragen, samen met de afrekening die al open stond. Kan het niet, dan komt de cloud van Bitwarden in beeld. De licentie
is daar hetzelfde als bij zelf hosten, er is een EU-regio en wij hoeven de server dan niet zelf bij
te houden. Dennie, eist een klant (bijvoorbeeld in een tender) dat de gegevens bij ons zelf blijven? Dan valt de cloud af.

Wat vinden jullie?

Groet,
Losseny

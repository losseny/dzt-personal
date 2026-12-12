# Concept: mail over de kluis (wachtwoorden en geheimen)

- **Wat het is:** concept van een mail van Losseny over één kluis voor DZT, tegelijk de reactie op het voorstel van Jona
  over Bitwarden (4 december 2026), die Losseny op 5 december 2026 toezegde.
- **Gebaseerd op:** [punten-mail-kluis.md](punten-mail-kluis.md) en [klantdocumentatie-bespreking.md](klantdocumentatie-bespreking.md)
  §3e tot en met §3i.
- **Aan wie en waar** (voorstel Claude, niet besloten): als antwoord in de thread van Jona ("Concept voorstel Bitwarden
  self-hosted (test DZT-portaalkoppeling)", thread-id `1a241b54276a17c7`), aan Jona en Dennie. Zo komen de reactie aan
  Jona en de vragen aan Dennie bij elkaar.
- **Opgesteld door:** Claude, 12 december 2026, op verzoek van Losseny (*"laten we de mail over de kluis opstellen"*).
- **Stand:** versie 5, 12 december 2026; niet in Gmail, niet verstuurd.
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

Jona, je voorstel is een goede basis: de fasering, de kosten per optie en de besluitpunten maken het makkelijk om er een
keuze op te maken. Ik heb er nog een paar dingen bij uitgezocht, vooral over het zelf hosten en de toegang via VPN.

Zelf hosten of de cloud
In het voorstel hosten we Bitwarden zelf, in een VM op Proxmox met een back-up naar een NAS. Dennie gaf al aan liever geen
NAS erbij te hebben. Ik zou daarnaast de cloud van Bitwarden als optie meenemen. De licentie is namelijk hetzelfde: zelf
hosten kan alleen met Enterprise ($6 per gebruiker per maand); dat is ook de prijs in de cloud. Er is een EU-regio.
Volgens Bitwarden zelf hebben ze ISO 27001, een SOC 2-rapport en een verwerkersovereenkomst. De kluis is end-to-end
versleuteld, dus ook in de cloud kunnen zij de inhoud niet lezen.

Het voordeel van zelf hosten is dat de gegevens bij ons staan. Het nadeel is dat wij dan de updates, certificaten en
back-ups doen. Dat is precies het stuk dat ik liever bij een professionele partij leg. De kluis in het portaal is een
mooi begin, maar wachtwoorden en secrets wil je laten beheren door software en mensen die daar dagelijks mee bezig zijn.
Die kunnen dat beter en veiliger dan wij, ook met AI erbij. Dennie, eist een klant (bijvoorbeeld in een tender) dat de
gegevens bij ons zelf blijven? Dan valt de cloud af.

Toegang via VPN
In het voorstel is de kluis buiten kantoor alleen via VPN bereikbaar. Voor ons team werkt dat goed, maar niet als we een
wachtwoord delen met een installateur of klant. Een Send-link wijst naar onze eigen server; zonder VPN kan de ontvanger
daar niet bij. Bij zelf hosten moet de server dan toch op internet, of we laten het delen via het portaal lopen (zie
hieronder). In de cloud speelt dit niet.

Fase 2: Secrets Manager en het portaal
Dit sluit aan op wat Dennie op 27 november als voorkeur noemde: het portaal leest met een eigen account dat alleen mag
lezen, per klant een project. Het portaal komt dan alleen bij de wachtwoorden die we delen, niet bij de interne. Omdat
alleen het portaal op internet hoeft, kan de kluis zelf dan wel achter de VPN blijven.

Wat Bitwarden niet vanzelf doet, is toegang per klus: iemand toegang geven die na de klus weer vervalt. Dat zou het
portaal kunnen regelen via de Public API. Dennie, nu kan een partner in Documentatie zelf een wachtwoord laten tonen. Is
dat zo bedoeld? Ik zou dat alleen in overleg en per klus willen.

Secrets Manager bewaart ook elke vorige waarde van een geheim; de gewone kluis alleen de laatste 5 wachtwoorden van een
login. Wie wat bekeek of kopieerde, staat in de event logs.

In fase 2 zou ik ook de IP-adressen uit de datasheets van klanten meenemen. Dan staan ze niet meer in Drive, waar ze
volgens het kennisartikel ook niet horen. Hetzelfde geldt voor de geheimen van Neryx: die worden nu met de hand in de .env
op de server gezet. Met Secrets Manager haalt de server ze zelf op.

Bij de besluitpunten zou ik nog navragen bij Bitwarden of Secrets Manager zelf gehost al kan; dat is op hun site nog niet
duidelijk. De afrekening stond al open.

Wat vinden jullie?

Groet,
Losseny

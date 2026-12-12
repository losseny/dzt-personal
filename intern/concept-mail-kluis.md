# Concept: mail over de kluis (wachtwoorden en geheimen)

- **Wat het is:** concept van een mail van Losseny over één kluis voor DZT, tegelijk de reactie op het voorstel van Jona
  over Bitwarden (4 december 2026), die Losseny op 5 december 2026 toezegde.
- **Gebaseerd op:** [punten-mail-kluis.md](punten-mail-kluis.md) en [klantdocumentatie-bespreking.md](klantdocumentatie-bespreking.md)
  §3e tot en met §3i.
- **Aan wie en waar** (voorstel Claude, niet besloten): als antwoord in de thread van Jona ("Concept voorstel Bitwarden
  self-hosted (test DZT-portaalkoppeling)", thread-id `1a241b54276a17c7`), aan Jona en Dennie. Zo komen de reactie aan
  Jona en de vragen aan Dennie bij elkaar.
- **Opgesteld door:** Claude, 12 december 2026, op verzoek van Losseny (*"laten we de mail over de kluis opstellen"*).
- **Stand:** versie 1, nog niet gelezen door Losseny; niet in Gmail, niet verstuurd.

---

**Aan:** Jona, Dennie
**Onderwerp:** Re: Concept voorstel Bitwarden self-hosted (test DZT-portaalkoppeling)

Hoi Jona en Dennie,

Jona, sorry dat mijn reactie later is dan ik beloofde. Ik heb je voorstel gelezen en het naast de vragen van Dennie en de
bespreking over de klantdocumentatie gelegd. Het is een goede basis.

**Het probleem**

Wachtwoorden staan nu op drie plekken: 1Password (volgens het teamdocument), de kluis van het portaal en "later Bitwarden"
(het kennisartikel over de klantdocumentatie). Dat moeten we snel oplossen.

**Mijn voorkeur: één kluis, Bitwarden**

Eén Bitwarden-organisatie voor drie dingen:

1. de interne wachtwoorden van DZT;
2. wachtwoorden die we via het portaal tijdelijk delen met klanten of installateurs;
3. later de geheimen van Neryx (Secrets Manager), zodat de server ze zelf ophaalt in plaats van een handmatige `.env`.

Ook de IP-adressen uit de datasheets van klanten kunnen erin, zodat die niet in Drive staan.

**Wat de kluis moet kunnen**

- **Delen met installateurs en klanten zonder account:** kort en eenmalig. Met Bitwarden Send kan dat: een link met een
  verloopdatum (1 uur tot 30 dagen), een maximaal aantal keer openen en een eigen wachtwoord.
- **Toegang per klus:** een installateur alleen toegang in overleg met ons en alleen voor de klus. Dat zit niet vanzelf in
  Bitwarden; het portaal kan het regelen via de Public API (iemand in een collectie zetten en er na de klus weer uithalen).
- **Bijhouden wie wat opende:** de event logs (Teams en Enterprise) leggen vast wie een wachtwoord bekeek of kopieerde.
- **Vorige waarden:** Bitwarden bewaart alleen de laatste 5 wachtwoorden van een login, niet van andere velden.
  Secrets Manager bewaart wel elke vorige waarde. De geschiedenis van IP, gebruikersnaam en notities lossen we in het
  portaal op.

**Waar we hem draaien**

Alleen via VPN, zoals in je voorstel, werkt goed voor het team, maar niet voor installateurs: een Send-link wijst naar onze
eigen server, en zonder VPN kunnen zij daar niet bij. De opties:

| | Bitwarden cloud (EU) | Zelf hosten: Hetzner of zoals Neryx (op kantoor, beheer via Headscale) |
|---|---|---|
| Licentie | Teams $4 of Enterprise $6 per gebruiker per maand | Enterprise $6 per gebruiker per maand (zelf hosten kan alleen met Enterprise) |
| Hardware | geen | een server bij een provider, of de VM op de grote server die Dennie noemde |
| Delen met installateurs (Send) | werkt | alleen als de server op internet staat |
| Beheer (updates, certificaten, back-ups) | Bitwarden | wij |
| Gegevens | bij Bitwarden, end-to-end versleuteld | bij ons |

De licentie is in beide gevallen hetzelfde; zelf hosten maakt het niet goedkoper. Het voordeel van zelf hosten is vooral
dat de gegevens bij ons staan. Bitwarden zegt zelf ISO 27001-gecertificeerd te zijn, met SOC 2 Type II en een
verwerkersovereenkomst; dat helpt bij onze eigen ISO-certificering als we voor de cloud kiezen.

**Wachtwoorden tijdelijk tonen via het portaal**

Twee manieren, allebei met alleen de gedeelde wachtwoorden bereikbaar voor het portaal, nooit de interne:

1. **Send:** het portaal maakt een Send-link aan voor de klus. De Bitwarden-server moet dan op internet staan.
2. **Secrets Manager:** het portaal leest met een eigen account (alleen lezen, per klant een project) en toont het
   wachtwoord aan een partner alleen tijdens de klus. Dan hoeft alleen het portaal op internet, en kan de kluis zelf
   achter de VPN blijven.

Na een klus met een externe het wachtwoord wijzigen.

**Vragen**

Dennie:

1. Is het zo bedoeld dat een partner in Documentatie in het portaal wachtwoorden kan laten tonen? Ik zou dat alleen in
   overleg en per klus willen.
2. Eist een klant (bijvoorbeeld in een tender) dat de gegevens bij DZT zelf blijven? Dat bepaalt of de cloud kan.
3. Send of Secrets Manager voor het tijdelijk tonen via het portaal?

Jona, voor je definitieve versie:

1. Neem de cloud (EU) mee als optie naast zelf hosten, met de kosten naast elkaar.
2. Neem de eisen hierboven mee: delen met externen, toegang per klus, event logs, vorige waarden.
3. Wat kost ons huidige 1Password-abonnement en wanneer verlengt het? Dat stond nog open.

Groet,
Losseny

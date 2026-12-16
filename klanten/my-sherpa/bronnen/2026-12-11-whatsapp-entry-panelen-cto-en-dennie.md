# Bron: WhatsApp-groep van de Sherpa, 11 december 2026, 14:13 tot 14:20: de Entry-panelen

- **Wat het is:** berichten en twee foto's van de CTO, en berichten van Dennie, in de WhatsApp-groep van de MY Sherpa, over de
  Paxton Entry-panelen.
- **Wie:** de CTO, Dennie, Losseny.
- **Wanneer:** vrijdag 11 december 2026, 14:13 tot 14:20 (Nederlandse tijd; tijden zoals in WhatsApp).
- **Aangeleverd door:** Losseny, 11 december 2026, als geplakte tekst en twee schermafdrukken van de chat, in de sessie met Claude.
- **Weggelaten:** de engineer code die de CTO noemde: `[geheim weggelaten]` (§6 van de CLAUDE.md; hoort in de kluis).
- **Foto's:** [2026-12-11-foto-entry-paneel-enter-pin.jpeg](2026-12-11-foto-entry-paneel-enter-pin.jpeg) (14:13) en
  [2026-12-11-foto-entry-paneel-about.jpeg](2026-12-11-foto-entry-paneel-about.jpeg) (14:18). Op de foto's staat geen code.
- **Waarom het hier staat:** §2r, fase A en B (Entry).

---

**De CTO, rond 14:13** (geplakt door Losseny):

> On this screen. Pressing * doesn't do anything.
>
> If I hit the cog wheel at the bottom right. I get 'enter engineer code' which is [geheim weggelaten]

Foto 14:13: een Paxton Entry-buitenpost met aanraakscherm ("enter pin", toetsenblok, terugpijl links onder, tandwiel rechts
onder), "TOUCH HERE TO CALL", kaartlezer "TAP CARD HERE", in een roestvrijstalen frame buiten.

**De CTO, rond 14:14** (geplakt door Losseny):

> We only have two panels, both are the same type

**Losseny, 14:14** (opgesteld door Claude):

> Thanks, that's the right panel! Could you tap the cog wheel, enter that engineer code and see if it opens the settings menu? If it does, please look for something like "Info" or "About" and send us a photo of the version number. Please don't change any settings.
>
> And how many Paxton intercom units are there in total, outdoor panels like this one and indoor screens?

**Het gesprek daarna** (uit de schermafdruk, letterlijk):

> Dennie, 14:14: I can answer that, there is one.
> Dennie, 14:15: and two controllers
> Dennie, 14:15: atleast , from my knowledge and mind
> CTO, 14:15: there's two, both the same same
> Dennie, 14:16: ah sorry for that, a new one added then? (doorphones)
> CTO, 14:16: two of these panels sorry if that's what youre meaning
> CTO, 14:16: yes two doorphones. only 1 is ever in use, the other is spare incase of failure
> Dennie, 14:16: aah oke that makes sense, we should upgrade the firmware on the other one as well then
> CTO, 14:16: yeah
> Dennie, 14:16: otherwise its not really a good spare...
> Dennie, 14:17: can you add it to the network? as we might do it directly as it needs to be alligned with the net2 software (unfortunately)

Foto 14:18 (scherm "about" op het paneel in gebruik): firmware version **2.18.6912**; panel name SHERPA; group name SHERPA;
serial number 7356108; IPv4 status **10.1.33.122**; SIP status registered.

> CTO, 14:18: Will I go dig the other one out of spare and get it on the network
> CTO, 14:19 (op Dennie, 14:17): The spare one yeah?
> Dennie, 14:19: I think that would be good , or we need to degrade the old NUC back to the old software and do it some other time
> Dennie, 14:19: also fine with my to fucus now on the new system
> CTO, 14:20: I'll go get the other spare one and plug it in to security network just now
> CTO, 14:20: 5 min
> Dennie, 14:20: ok great

**De CTO, rond 14:31** (geplakt door Losseny):

> Spare panel
> Address conflict. Must be static ip same as the in-use one

Foto 14:31 ([2026-12-11-foto-entry-reservepaneel-about.jpeg](2026-12-11-foto-entry-reservepaneel-about.jpeg); scherm "about"
op het reservepaneel, losgehaald, op tafel): firmware version **2.18.6912**; panel name SHERPA; group name SHERPA; serial number
7540789; IPv4 status **address conflict**; SIP status **network address not assigned**.

**De CTO, na 14:31** (geplakt door Losseny; antwoord op de vraag om het reservepaneel los te koppelen en het paneel in gebruik na
te kijken):

> Spare panel removed.
>
> In-use panel, confirmed 10.1.33.122 sip registered

---

**Wat erin staat** (Gevonden, Claude, 11 december 2026):
- Twee Entry-panelen van hetzelfde type: één in gebruik, één reserve. Binnenposten: geen (op de vraag naar buitenpanelen
  en binnenschermen samen antwoordde de CTO "there's two, both the same").
- De engineer code via het tandwiel werkt op het paneel in gebruik (het menu "about" ging open).
- Paneel in gebruik: firmware 2.18.6912, 10.1.33.122 (VLAN 33, net als de oude NUC op 10.1.33.80), SIP geregistreerd (welke
  SIP-server: [onbekend]).
- **Besluit Dennie, 14:16:** ook het reservepaneel bijwerken. De CTO sluit het aan op het securitynetwerk (14:20).
- **Reservepaneel (14:31):** ook 2.18.6912; zelfde naam en groep; zelfde vaste IPv4-adres als het paneel in gebruik, dus een adresconflict. Of het paneel in gebruik daar last van had: [onbekend] (aan de CTO gevraagd na te kijken: voorstel, of verstuurd [onbekend]).
- **Besluit Losseny, 11 december 2026:** *"eerst het paneel in gebruik bijwerken"*; het reservepaneel daarna (manier nog te kiezen: tijdelijk ander vrij adres, na elkaar met het paneel in gebruik los, of via IPv6 als de utility het ondanks het conflict ziet).
- **Gezegd door Losseny, 11 december 2026:** "nee we blijven onze update plan gewoon volgen" (na de zinnen van Dennie over
  "degrade the old NUC" en "focus now on the new system"; wat Dennie daarmee bedoelde: niet nagevraagd).

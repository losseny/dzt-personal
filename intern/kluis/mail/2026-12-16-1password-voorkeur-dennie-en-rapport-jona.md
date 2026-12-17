# Mails: rapport van Jona, antwoord van Bitwarden en Dennie kiest voorlopig voor 1Password (16 december 2026)

- **Wat het is:** Jona stuurt het antwoord van Bitwarden en zijn rapport (versie 2.0); Dennie komt terug op zijn akkoord voor Bitwarden EU en vraagt een proef met 1Password
- **Van / aan / cc:** 1) tot en met 3) van Jona aan Dennie en Losseny; 4) van Dennie aan Losseny en Jona
- **Datum en tijd:** woensdag 16 december 2026: 1) 09:18 (08:18 UTC); 2) 10:14 (09:14 UTC); 3) 10:57 (09:57 UTC); 4) 14:11 (13:11 UTC)
- **Waar het origineel staat:** Gmail: 1) "Fwd: [#964877] - Questions on self-hosted Enterprise with Secrets Manager (small team, NL)", thread-id `1a27deeda7b37ecb`; 2) tot en met 4) "Re: Concept voorstel Bitwarden", thread-id `1a27e21fbe6f9286`
- **Bijlagen:** bij 2) "Onderzoek wachtwoordbeheer DZT v2.0.pdf" (hier [../bijlagen/2026-12-16-onderzoek-wachtwoordbeheer-dzt-v2.0-jona.pdf](../bijlagen/2026-12-16-onderzoek-wachtwoordbeheer-dzt-v2.0-jona.pdf))
- **Verwant:** [2026-12-16-bitwarden-eu-besluit-en-lokale-back-up.md](2026-12-16-bitwarden-eu-besluit-en-lokale-back-up.md) (het akkoord van Dennie om 11:15 en het antwoord van Losseny om 13:33, tussen 3 en 4)
- **Opgehaald door:** Claude, 17 december 2026, op verzoek van Losseny (*"haal mijn mails van deze week op"*)
- **Weggelaten:** handtekeningen en geciteerde eerdere mails
- **Waarom het hier staat:** het besluit van 16 december 2026, 11:15 voor Bitwarden EU geldt niet meer; er is een proef gevraagd aan Losseny en Jona

## De mail (letterlijk)

### 1. Jona, 09:18 (doorgestuurd antwoord van Bitwarden, 14 december 2026)

Hierbij de reactie van bitwarden op mijn email.

Hi Jona,

Thanks for reaching out!

To answer your questions:
*Secrets Manager licensing*: Bitwarden treats Secrets Manager with its own user seat count, and access is enabled per member using Activate Secrets Manager. When subscribing, you choose the number of Secrets Manager seats (up to your Password Manager subscription total), and Bitwarden can auto-scale seats and machine accounts as users/accounts are added.

*Minimum seats / growth:* Bitwarden Enterprise Password Manager has a base of 1 user and supports unlimited users overall. For Secrets Manager, seats can be adjusted later, and the subscription can auto-scale as your team grows.

*Secret version history*: Secrets Manager keeps up to 10 previously saved secret values. The restore method is in the UI: open Version history, copy the older value, paste it back into the secret, and save. Self-hosted Secrets Manager is supported for Enterprise.

*Event logs on self-hosted*: Bitwarden’s event log documentation for Teams/Enterprise includes Password Manager events such as Viewed item, Viewed password, and Copied password, as well as Secrets Manager events. Event logs are retained indefinitely, although the UI can display up to 367 days at a time.

If you have any more questions, please let us know!

*Kind Regards,*
Ethan

### 2. Jona, 10:14

Dennie, Losseny,

In de bijlage het rapport over wachtwoordbeheer (versie 2.0). Het vervangt het voorstel van 14 december en vergelijkt 1Password Business EU met Bitwarden Enterprise EU op de vijf uitgangspunten van Dennie.

Nieuw ten opzichte van de vorige versie:
- 1Password is ook ISO 27001-gecertificeerd (plus 27017, 27018 en 27701). Beide pakketten voldoen daarmee aan alle vijf eisen.
- De antwoorden van Bitwarden support zijn verwerkt: aparte plekken voor Secrets Manager, versiegeschiedenis en zelf hosten met Secrets Manager.
- Volgens de helppagina's rekent Bitwarden alleen in USD. Bitwarden heeft dat zelf nog niet bevestigd.

Mijn advies blijft Bitwarden Enterprise in de EU-cloud, met Secrets Manager voor het portaal en Neryx. Dat is mijn eigen afweging; de onderbouwing staat in het rapport.

Om verder te kunnen heb ik van jullie nodig:
- de keuze tussen de twee pakketten
- of het huidige 1Password-account op 1password.com of 1password.eu staat (zie het inlogadres) [in de mail staan hier omgezette links]
- hoeveel mensen toegang krijgen tot Secrets Manager
- wie de koppeling met het portaal en Neryx bouwt

Na het besluit maak ik het plan van aanpak als apart document.

### 3. Jona, 10:57

Dennie, Losseny,

Kleine correctie op mijn vorige mail: Gmail heeft de twee inlogadressen van 1Password in de vraaglijst omgezet in rare links. Die kun je negeren.

De vraag is: eindigt het inlogadres van ons 1Password-account op .com of op .eu? Bij .com staan onze gegevens in de VS en wordt er in dollars gefactureerd, bij .eu in de EU en in euro.

### 4. Dennie, 14:11

Hoi Losseny en Jona,

Ik kom even terug op mijn akkoord van vanmorgen voor Bitwarden EU. Zet de overstap en de inrichting van de lokale back-up voor Bitwarden voorlopig on hold. Mijn voorkeur gaat bij nader inzien uit naar 1Password Business in de EU.

Voor mij geven twee dingen de doorslag.

Als we aan boord zonder internet een server opleveren en het beheerderswachtwoord wijzigen, wil ik dat de engineer het nieuwe wachtwoord direct veilig kan opslaan. In de 1Password-app kan dat offline en synchroniseert de wijziging zodra er weer verbinding is. De Bitwarden-app kan offline alleen bestaande gegevens lezen. Een lokale back-up lost dat niet op.

Daarnaast wil ik dat een engineer en het portaal voor hetzelfde systeem altijd met één en hetzelfde wachtwoord werken. Losseny, ik begrijp je voorstel om gedeelde klantwachtwoorden alleen in Secrets Manager te zetten. Hoe komt de engineer daar dan aan boord bij als het portaal onbereikbaar is? Met 1Password kunnen we de engineer en het portaal toegang geven tot hetzelfde item. Het portaal krijgt dan alleen leesrechten op een aparte kluis per schip of locatie met uitsluitend de gegevens die we mogen delen.

Ook financieel zie ik op basis van de huidige raming geen duidelijke besparing zodra we Secrets Manager meetellen.

Willen jullie dit voor één testschip met 1Password Business toetsen? Wijzig offline een testwachtwoord, herstel de verbinding en controleer of het portaal daarna de nieuwe waarde uitleest. Laat ook zien dat een installateur alleen tijdens de klus bij de vrijgegeven gegevens van dat schip kan en dat we achteraf kunnen zien wie wat heeft opgevraagd.

De eis voor een versleutelde lokale back-up die we aantoonbaar kunnen terugzetten blijft staan. Als jullie bij deze proef een concrete beperking van 1Password tegenkomen, hoor ik die graag voordat we definitief kiezen.

Groet,
Dennie

## Wat eruit volgt

- **Besluit Dennie** (16 december 2026, 14:11): Bitwarden EU en de lokale back-up daarvan on hold. **Voorkeur**, nog geen definitieve keuze: 1Password Business EU.
- **Gevraagd** (Dennie aan Losseny en Jona): een proef met 1Password Business voor een testschip. Termijn: niet genoemd. Wie het doet: niet verdeeld.
- **Gevraagd** (Dennie aan Losseny): hoe komt de engineer aan boord bij een wachtwoord in Secrets Manager als het portaal onbereikbaar is?
- **Vervallen:** "ik neem dit mee in het plan van aanpak" (Losseny, 13:33) voor de lokale back-up van Bitwarden.

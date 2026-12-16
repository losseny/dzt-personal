# Bitwarden in de documentatie van het portaal: de openingsmail van Dennie (27 november 2026)

- **Wat het is:** het eerste bericht van de thread over Bitwarden en de kluis van het portaal. Het antwoord van Losseny en
  de reactie van Dennie staan al letterlijk in de roadmap:
  `~/Projects/roadmap/bronnen/2026-12-01-mail-kluis-en-geheimen.md` (bronnen B15 en B16). Deze openingsmail stond daar niet.
- **Van / aan / cc:** van Dennie Zaad; aan Jona van der Kroon en Losseny Diaby; geen cc.
- **Datum en tijd:** vrijdag 27 november 2026, 11:13 (Nederlandse tijd).
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Bitwarden in de documentatie van het portaal: opzet en vraag",
  thread-id `1a21c7f62a0a7170`.
- **Bijlagen:** "Opzet DZT-portaal en wachtwoordbeheer.pdf" (de tekening waar B15 naar verwijst; de inhoud is niet opgehaald).
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026; vastgelegd door Claude.

## Wat nu bekend is over B15 en B16 (tijden)

- B15, Losseny aan Dennie: vrijdag 27 november 2026, 12:59, geen cc.
- B16, Dennie aan Losseny: vrijdag 27 november 2026, 14:11, geen cc.

## De mail (letterlijk)

> Hoi Jona en Losseny,
>
> Ik wil weten of we Bitwarden kunnen gebruiken voor de wachtwoorden in de documentatie van het portaal: versleuteld in
> Bitwarden, maar wel te bekijken in het portaal als je bent ingelogd. In de bijlage zit een tekening van hoe het portaal nu
> in elkaar zit, met de opties.
>
> Kort hoe het nu werkt: de wachtwoorden in de documentatie staan versleuteld in een eigen kluis van het portaal. Een klant
> ziet in My DZT alleen wat wij voor hem markeren, en pas na de code uit zijn authenticator-app. Het wachtwoord staat een
> minuut in beeld en elke keer dat het getoond wordt, wordt vastgelegd. Daarnaast gebruiken we 1Password voor het team.
>
> De opties met Bitwarden:
>
> 1. Bitwarden Secrets Manager (mijn voorkeur als we dit doen). Het portaal krijgt een eigen account dat alleen mag lezen,
>    per klant een project in Bitwarden, en leest het wachtwoord vers op via de SDK. Voor de gebruiker blijft het hetzelfde:
>    inloggen, code, wachtwoord.
> 2. De gewone Bitwarden-kluis via de CLI. Liever niet: die kluis is end-to-end versleuteld, en om hem onbewaakt te openen
>    moet het masterwachtwoord op de server staan.
> 3. Alleen een link per apparaat naar het item in Bitwarden. Simpel, maar dan kan de klant er niet bij.
>
> Mijn vragen aan jullie:
>
> - Willen we naar één plek voor alle wachtwoorden, dus Bitwarden in plaats van 1Password en de kluis van het portaal? Of
>   alleen de documentatie koppelen?
> - Wat werkt voor jullie in het dagelijks werk aan boord en bij de klant?
> - Losseny, zie jij technische bezwaren, of ken je Secrets Manager al?
>
> Het is een verkenning: er is nog niets gebouwd of afgesproken. Laat het me weten, dan nemen we het daarna samen door.
>
> Dank jullie wel.

[handtekening weggelaten]

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

- Een vraag om mening aan Jona en Losseny (beiden in Aan), en één vraag persoonlijk aan Losseny: of hij technische bezwaren
  ziet of Secrets Manager al kent. Geen deadline. Losseny heeft dezelfde dag geantwoord (B15).
- Vervolgpunten voor Losseny uit het antwoord van Dennie (B16), zonder deadline: een moment plannen om de code van de kluis
  samen door te lopen; uitzoeken of de self-hosted versie van Bitwarden de teamfuncties heeft (gedeelde mappen, rechten);
  kijken of RunCloud de back-up en de updates makkelijker maakt. Dennie zegt een lijst van ongeveer 47 geheimen toe.

# Mail: Neryx: nachtelijke databaseback-up naar DZT-opslag, van Dennie (11 december 2026)

- **Wat het is:** Dennie wil de nachtelijke back-up van de Neryx-database onder beheer van DZT brengen en verdeelt het werk.
- **Van / aan / cc:** van Dennie; aan Losseny en Jona; geen cc.
- **Datum en tijd:** vrijdag 11 december 2026, 13:16 (Nederlandse tijd; 12:16 UTC).
- **Waar het origineel staat:** Gmail, onderwerp "Neryx: nachtelijke databaseback-up naar DZT-opslag", thread-id
  `1a26508d27a474fa`.
- **Bijlagen:** geen.
- **Opgehaald door:** Claude, 11 december 2026, op verzoek van Losseny.
- **Waarom het hier staat:** vervolg op de back-upcontrole van 9 december 2026 ([../2026-12-09-back-up-controle.md](../2026-12-09-back-up-controle.md)).

---

> Hoi Losseny en Jona,
>
> Losseny, goed dat je de versleutelde back-up hebt teruggezet en alle 66
> tabellen hebt gecontroleerd. Nu wil ik de nachtelijke databaseback-up onder
> DZT-beheer brengen.
>
> Jona, kun jij met de Cloudflare-beheerder een privé-R2-bucket in het
> DZT-account regelen, met een accounttoken dat alleen op die bucket mag
> lezen en schrijven? Zet het token en de herstelsleutel in de DZT-kluis in
> 1Password, niet in de mail.
>
> Losseny, wil jij daarna de eerste upload doen en de kopie vanuit R2
> terugzetten in een aparte testdatabase? Laat even weten zodra de eerste
> geplande nachtelijke run is gelukt én je hebt getest dat een mislukte of
> gemiste run een melding naar support@dztechnologies.nl stuurt.
>
> Als toegang tot Cloudflare dit blokkeert, laat me dan weten wie of wat er
> nodig is.
>
> Groet,
> Dennie

---

**Gevraagd:** Jona: een privé-R2-bucket in het DZT-account met een token alleen voor die bucket; token en herstelsleutel in
1Password (de DZT-kluis). Losseny, **daarna**: de eerste upload, de kopie uit R2 terugzetten in een aparte testdatabase, en melden
zodra de eerste geplande nachtelijke run is gelukt én getest is dat een mislukte of gemiste run een melding naar
support@dztechnologies.nl stuurt. Termijn: niet genoemd. **Gezegd door Dennie:** de kluis is 1Password.

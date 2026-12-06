# Neryx Client Guardian op GitHub: netwerkdiagnose, tijdcheck en NL/EN (2 december 2026)

- **Wat het is:** mail van Dennie Zaad aan Jona van der Kroon, met Losseny in de cc, over de nieuwe versie van de Neryx Client Guardian op GitHub (branch vpn-instabiel).
- **Van / aan / cc:** van Dennie Zaad (dennie@dztechnologies.nl); aan Jona van der Kroon (jona@dztechnologies.nl); cc Losseny Diaby (losseny@dztechnologies.nl).
- **Datum en tijd:** woensdag 2 december 2026, 13:03 Nederlandse tijd (API: 2026-12-02T12:03:53Z).
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Neryx Client Guardian op GitHub: netwerkdiagnose, tijdcheck en NL/EN", thread-id 1a236a3f5229521c.
- **Bijlagen en links:** geen bijlagen. Links (de inhoud is niet opgehaald):
  - Repo: https://github.com/dz-technologies-dev/neryx-client-guardian
  - Branch: https://github.com/dz-technologies-dev/neryx-client-guardian/tree/vpn-instabiel
  - README: https://github.com/dz-technologies-dev/neryx-client-guardian/blob/vpn-instabiel/README.md
  - docs/NERYX-INTEGRATIE.md: https://github.com/dz-technologies-dev/neryx-client-guardian/blob/vpn-instabiel/docs/NERYX-INTEGRATIE.md
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026

## De mail (letterlijk)

De Google-redirect-URL's zijn ingekort tot de doel-URL.

> Hoi Jona,
>
> De nieuwe versie van de Neryx Client Guardian staat op GitHub. Je hebt al
> toegang via je account JonaDZT.
>
> Repo:
> https://github.com/dz-technologies-dev/neryx-client-guardian
> Branch met het nieuwe werk:
> https://github.com/dz-technologies-dev/neryx-client-guardian/tree/vpn-instabiel
> README met screenshots:
> https://github.com/dz-technologies-dev/neryx-client-guardian/blob/vpn-instabiel/README.md
> Koppeling met Neryx (status.json, bundels, runbooks):
> https://github.com/dz-technologies-dev/neryx-client-guardian/blob/vpn-instabiel/docs/NERYX-INTEGRATIE.md
>
> Wat er nieuw in zit:
> - Netwerkdiagnose stap 1: waarom de laptop niet bij de Management Server
> komt (DNS, VPN die steeds wegvalt, route, subnetconflict).
> - Netwerkdiagnose stap 2: server bereikbaar maar Smart Client komt er niet
> in. De Guardian leest het Smart Client-log en kan de servernaam zelf
> koppelen (knop "Servernaam koppelen").
> - Monitor voor een instabiel netwerk (router, internet, VPN) en
> diagnosebundels voor de engineer of Neryx.
> - Smart Client wordt automatisch herstart als het live beeld bevriest (0
> fps), maar niet als het netwerk de oorzaak is.
> - Tijdcheck (NTP): klok van de laptop en van de Management Server, met de
> Neryx-box als tijdserver van de locatie en een knop "Tijd synchroniseren".
> - De app is tweetalig (NL/EN). Docs en screenshots zijn in het Engels.
>
> Let op: dit staat nog op de branch en is nog niet gemerged naar main. Er is
> ook nog geen ondertekende release (0.4.4), dus laptops krijgen het nog niet
> via auto-update.
>
> Groet,
> Dennie

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

- Losseny staat alleen in de cc; de mail is gericht aan Jona. Voor Losseny is het ter informatie.
- Er staat geen uitdrukkelijke taak of vraag in de mail, ook niet aan Jona: Dennie meldt dat de nieuwe versie op GitHub staat, wat er nieuw in zit, en dat het nog niet gemerged en nog niet als ondertekende release (0.4.4) beschikbaar is.
- Geen deadline. Geen ticket- of issuenummers; wel genoemd: branch vpn-instabiel, release 0.4.4, GitHub-account JonaDZT.

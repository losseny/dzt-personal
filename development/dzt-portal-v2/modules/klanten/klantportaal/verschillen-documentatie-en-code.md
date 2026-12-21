# Klantportaal: verschillen tussen documentatie en code

**Module:** [Klantportaal](klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| Kop van `klantportaal/routes.mjs:4-5` en `klantportaal/scherm.js:1-2`: alles is lezen, behalve een vraag en een reactie | Ook `POST /api/mijnakkoord` maakt een ticket, `POST /api/mijnvoorkeur` wijzigt `care_contract` en `gebruiker`, `POST /api/mijnwachtwoord` schrijft de audit (`klantportaal/routes.mjs:466-536`) |
| Kop van `klantportaal/routes.mjs:5-6`: "Er gaat niets naar de klant: geen mail, geen push" | `POST /api/klanttoegang/:id/uitnodigingmail` in hetzelfde bestand stuurt een mail met de flag `klantlogin.mail` aan (`klantportaal/routes.mjs:731-737`) |
| Kop van `klantportaal/routes.mjs:12-13`: de eigenaar mag elk portaal bekijken, "Verder niemand van het team" | Het team kijkt mee bij de democlant en bij een klant van een eigen lopend project (`klantportaal/routes.mjs:211-213`, `klantportaal/routes.mjs:236`) |
| Kop van `webofferte/webofferte.mjs:11-12`: de klant ziet zijn offertes, de eigenaar alles, "Verder niemand" | Ook een aangewezen meekijker, het team bij de democlant of het eigen project en een linkgast (`webofferte/webofferte.mjs:327-340`) |
| `CLAUDE.md:2892`: een vraag wordt een ticket in Triage "op niemands naam" | Met `aan` staat het ticket meteen op een lid van het projectteam (`klantportaal/routes.mjs:549-555`); `CLAUDE.md:2924-2926` beschrijft dat later wel |
| `CLAUDE.md:2904-2905`: een apparaatnaam die een hostnaam is, verlaat de server niet; de klant ziet "Server 1" | Namen gaan mee zoals ze in de documentatie staan; de filters zijn weg sinds 20 november (`klantportaal/routes.mjs:74-77`, `klantportaal/routes.mjs:327`); `CLAUDE.md:2888-2889` zegt dat ook |
| `CLAUDE.md:2931`: "Geen IP-adressen (K4): ... IP, serie en logins blijven binnen DZT" | IP, serie en MAC gaan mee in `GET /api/mijn` en staan in het scherm (`klantportaal/routes.mjs:327`, `klantportaal/scherm.js:136`, `klantportaal/scherm.js:632`) |
| `CLAUDE.md:2899`: de proefserver met `--project` kopieert zonder ip, serienummer en instructie | `klantportaal/proef.mjs:31` kopieert `ip`, `serie`, `beugel` en `instructie`; het commentaar `klantportaal/proef.mjs:4-5` zegt dat ook |
| `CLAUDE.md:2950`: `POST /api/offertes/:id/web` met de zip als base64, "hooguit 10 MB" | De route neemt tot 25 MB (`webofferte/webofferte.mjs:27`, `webofferte/webofferte.mjs:205`); de beschrijving van de MCP-tool noemt 10 MB (`mcp-tools.mjs:400`) |
| `CLAUDE.md:2953`: `ref` in version.json "moet het offertenummer bevatten" | `ref` moet gelijk zijn aan het nummer, hoofdletters maken niet uit (`webofferte/webofferte.mjs:210`) |
| `CLAUDE.md:2975-2976`: bij alleen offertes geven tekening, document, factuur en reactie 404 | Ook de systeemdocumentatie en de modelfoto geven 404 (`klantportaal/routes.mjs:396`, `klantportaal/routes.mjs:419`); `POST /api/mijnwachtwoord` niet (`klantportaal/routes.mjs:496-514`) |
| Commentaar `klantportaal/routes.mjs:603-604`: de order is een offerte met akkoord of PO; datums alleen vooruit in de trein | `POST /api/zendingen` keurt alleen dat de offerte niet afgewezen of vervallen is (`klantportaal/routes.mjs:609`); `keurZending` keurt de vorm van een datum, niet de volgorde (`klantportaal/routes.mjs:119`) |
| `migraties/1240-klantlogin-mail.sql:6`: een bekend toestel 90 dagen | 30 dagen (`klantportaal/login.mjs:250`); ingekort door `migraties/1612-klanttoestel-30-dagen.sql:1-4` |
| `klantportaal/scherm.js:407`: de stand van een levering komt uit orderbevestigingen en verzendberichten van leveranciers | In deze module vult alleen de eigenaar zendingen met de hand (`klantportaal/routes.mjs:602-627`); `migraties/1189-klantportaal.sql:51` en `CLAUDE.md:2910` noemen het lezen van de orders-mailbox als "straks" en "Nog niet" |
| `CLAUDE.md:4012`: tot het script in een webofferte is opgelost "publiceert alleen de eigenaar" | Een ander met `offerte.schrijven` publiceert een webversie bij zijn eigen concept via Claude (`webofferte/webofferte.mjs:186-190`, `webofferte/webofferte.mjs:181-182`) |

# Klantportaal: flags en instellingen

**Module:** [Klantportaal](klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `klantportaal` | Uit: de routes van het portaal en `/auth/klant/` (behalve `uit`) geven 404; de webofferte bestaat niet voor de klant en het team | false | `migraties/1189-klantportaal.sql:72`; `klantportaal/routes.mjs:30`, `klantportaal/routes.mjs:228`; `server.mjs:1367`; `webofferte/webofferte.mjs:332` |
| `klantlogin.mail` | Aan: klantmails gaan via de relay. Uit: alleen een rij `schaduw` | false | `migraties/1240-klantlogin-mail.sql:46-48`; `klantportaal/klantmail.mjs:15`, `klantportaal/klantmail.mjs:101` |
| `offertelink.mail` | Aan: code per mail bij accepteren via een link. Uit: schaduw en accepteren via de link kan niet | false | `migraties/1322-offerte-link-code.sql:24-26`; `webofferte/linkcode.mjs:20`, `webofferte/linkcode.mjs:64` |
| `werk` (van Werk) | Vereist voor de kabelimport | false | `migraties/1020-werk.sql:135`; `klantportaal/routes.mjs:634` |
| `voortgang` (van Projectuitvoering) | De voortgang in `GET /api/mijn` | true | `migraties/1316-voortgang.sql:38`; `klantportaal/routes.mjs:365` |
| `klant.portaal_alleen_offertes` (kolom per klant) | Het portaal alleen voor offertes en contracten | false | `migraties/1242-klant-alleen-offertes.sql:4` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Vragen per account per dag | 10 | `klantportaal/routes.mjs:31` |
| Wachtwoorden tonen per account per dag | 20 | `klantportaal/routes.mjs:32` |
| Reacties per account per dag | 30 | `klantportaal/routes.mjs:33` |
| Lijsten in `GET /api/mijn` | tickets 60, offertes 60, orders 40, facturen 60, documenten 100 | `klantportaal/routes.mjs:258`, `:269`, `:277`, `:307`, `:310` |
| Kabelimport | CSV tot 500 kB, hooguit 5000 kabels | `klantportaal/routes.mjs:636`, `klantportaal/routes.mjs:641` |
| Foute codes tot het slot | 5, slot 15 minuten | `klantportaal/login.mjs:93`, `klantportaal/login.mjs:513` |
| Sessie | 7 dagen glijdend, hooguit 30; verlengen hooguit eens per 5 minuten | `klantportaal/login.mjs:145`, `klantportaal/login.mjs:662` |
| Eenmalige link | 7 dagen | `klantportaal/login.mjs:286`, `klantportaal/routes.mjs:725` |
| Mailcode | 6 cijfers, 10 minuten, 5 pogingen | `klantportaal/login.mjs:110`, `klantportaal/login.mjs:259`, `klantportaal/login.mjs:267` |
| Klantmails per account per uur | 3 | `klantportaal/klantmail.mjs:16` |
| Foute codes per 24 uur tot de coderoute dicht | 10 | `klantportaal/inlogfout.mjs:10` |
| Foute wachtwoorden per uur tot de rem | 10, dan 60 seconden | `klantportaal/inlogfout.mjs:10` |
| Minimale duur van een codevraag | 300 ms | `klantportaal/login.mjs:123` |
| Bekend toestel | 30 dagen | `klantportaal/login.mjs:250` |
| Herstelcodes, passkeys, challenge | 10, hooguit 10, 5 minuten | `klantportaal/login.mjs:96` |
| Bewijs voor een app | 60 seconden | `klantportaal/login.mjs:109` |
| Wachtwoord | 12 tot 200 tekens | `klantportaal/login.mjs:78-85` |
| Pogingen per IP op de login | 20 per 10 minuten (in het geheugen) | `server.mjs:1266-1273`, `server.mjs:1369` |
| Webofferte: zip, uitgepakt, bestanden | 25 MB, 80 MB, 300 | `webofferte/webofferte.mjs:27` |
| Uploadadres | 15 minuten | `webofferte/webofferte.mjs:30` |
| Opmerkingen, besluiten per dag | 50, 20 | `webofferte/webofferte.mjs:31` |
| Foute adressen per link per uur | 5 | `webofferte/link.mjs:18` |
| Code-mails per link per uur, foute pogingen per code | 3, 5 | `webofferte/linkcode.mjs:21` |

## Wat de module op het toestel bewaart

- `__Host-dzt_klant`: de sessie, 30 dagen (`klantportaal/login.mjs:88-89`, `klantportaal/login.mjs:147`).
- `__Host-dzt_toestel`: een bekend toestel, 30 dagen (`klantportaal/login.mjs:111`, `klantportaal/login.mjs:251`).
- `__Host-dzt_ol_<link>`: een toestel dat een persoonlijke link kent, tot de dag na de geldig-tot-datum (`webofferte/link.mjs:21`, `webofferte/link.mjs:80`).
- De cache `dzt-offerte-1` van de servicewerker van de webofferte (`webofferte/webofferte.mjs:524`).
- Het scherm van Mijn DZT en de inlogpagina gebruiken geen `localStorage` of `indexedDB` (gezocht in `klantportaal/*.js` en `webofferte/*.js`).

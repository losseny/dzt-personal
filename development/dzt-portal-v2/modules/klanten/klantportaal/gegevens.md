# Klantportaal: gegevens

**Module:** [Klantportaal](klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Tabellen van deze module

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `klant_toegang` | Welke klant een klantaccount ziet: gebruiker, klant, door wie, sinds | `migraties/1189-klantportaal.sql:21` | `klantportaal/routes.mjs`, `klantportaal/login.mjs`, `klantportaal/klantmail.mjs`, `klantportaal/proef.mjs`, `webofferte/webofferte.mjs`; volgens de inventaris van tabellen ook `care/rapport.mjs`, `werk/dubbel.mjs`, `werk/projecten.mjs` en `werk/routes.mjs` `[onbekend]` hoe |
| `zending` | Een zending bij een order: omschrijving, vervoerder, tracking, zes datums, `row_version` | `migraties/1189-klantportaal.sql:52` | `klantportaal/routes.mjs`, `klantportaal/demo.mjs` |
| `projectdoc_kabel` | De kabellijst per project: nummer, soort, van en naar (rij of naam), poort, lengte, raming, gepland, revisie, paneel | `migraties/1189-klantportaal.sql:31`; kolommen in `migraties/1228-projectdoc-kabel.sql:10-16` | geschreven door `klantportaal/routes.mjs` (import), `klantportaal/demo.mjs` en `werk/engineering.mjs`; gelezen ook door `werk/projectdoc.mjs`, `vraagdzt/vraag.mjs` |
| `klant_login` | Per account: wachtwoord (scrypt), geheim van de code-app (versleuteld), nieuw geheim, laatste codestap, foute pogingen, slot, uitnodiging (SHA-256) en geldig tot, `webauthn_id` | `migraties/1213-klant-login.sql:6`; `migraties/1214-klant-herstel-passkey.sql:7`; CHECK in `migraties/1240-klantlogin-mail.sql:17` | `klantportaal/login.mjs`, `klantportaal/routes.mjs`, `klantportaal/login-cli.mjs` |
| `klant_herstelcode` | Tien herstelcodes per account, alleen de SHA-256; wanneer gebruikt | `migraties/1214-klant-herstel-passkey.sql:9` | `klantportaal/login.mjs` |
| `klant_passkey` | Passkeys: credential-id, algoritme, publieke sleutel (JWK), teller, naam, gemaakt, laatst | `migraties/1214-klant-herstel-passkey.sql:16` | `klantportaal/login.mjs` |
| `login_app` | Apps die de DZT-login gebruiken, met vast terugadres | `migraties/1215-login-apps.sql:8` | `klantportaal/login.mjs`, `klantportaal/login-cli.mjs` |
| `login_app_toegang` | Wie welke app mag | `migraties/1215-login-apps.sql:14` | `klantportaal/login.mjs`, `klantportaal/login-cli.mjs` |
| `login_sleutel` | Het sleutelpaar voor de bewijzen; de privésleutel versleuteld | `migraties/1215-login-apps.sql:20` | `klantportaal/login.mjs` |
| `klant_mailcode` | De lopende code per account en doel (`instellen`, `toestel`): SHA-256, geldig tot, pogingen | `migraties/1240-klantlogin-mail.sql:19` | `klantportaal/login.mjs` |
| `klant_toestel` | Bekende toestellen: SHA-256 van het cookie, account, geldig tot | `migraties/1240-klantlogin-mail.sql:28`; looptijd in `migraties/1612-klanttoestel-30-dagen.sql:4` | `klantportaal/login.mjs`, `klantportaal/routes.mjs` |
| `klant_mail` | Elke klantmail: account, soort, stand, korte reden; nooit adres, code of tekst | `migraties/1240-klantlogin-mail.sql:36` | `klantportaal/klantmail.mjs`, `klantportaal/login.mjs`, `scripts/klantmail.mjs` |
| `inlog_fout` | Foute codes en wachtwoorden: soort (`klantcode`, `linkcode`, `wachtwoord`), sleutel (id of hash), tijd | `migraties/1611-inlog-fouten.sql:8` | `klantportaal/inlogfout.mjs`, `webofferte/linkcode.mjs`; opgeruimd door `achtergrond.mjs:273` |
| `offerte_web` | Een bundel per offerteversie: zip-hash, ref, hash, binding, geldig tot, basisbedrag, opties, `vervangen` | `migraties/1232-webofferte.sql:11` | `webofferte/webofferte.mjs`, `webofferte/link.mjs`, `webofferte/demo.mjs`, `klantportaal/routes.mjs` |
| `offerte_web_bestand` | De bestanden uit de zip zoals ze geserveerd worden | `migraties/1232-webofferte.sql:29` | `webofferte/webofferte.mjs`, `webofferte/demo.mjs` |
| `offerte_web_opmerking` | Opmerkingen per sectie, met `intern`, `antwoord_op`, `link_id` | `migraties/1232-webofferte.sql:36`; `migraties/1287-offerte-meekijker.sql:12`; `migraties/1320-offerte-link.sql:43` | `webofferte/webofferte.mjs` |
| `offerte_web_besluit` | Submit of accept: naam, bedrijf, e-mail, account-e-mail, verschil, opties, totaal, hash, tijd, IP, user-agent, bevestigd | `migraties/1232-webofferte.sql:49`; `migraties/1320-offerte-link.sql:45` | `webofferte/webofferte.mjs` |
| `offerte_web_upload` | Eenmalig uploadadres: SHA-256 van het token, verloopt, zip, gekoppelde versie | `migraties/1253-webofferte-upload.sql:6` | `webofferte/webofferte.mjs` |
| `offerte_meekijker` | Wie de eigenaar bij welke offerte aanwees | `migraties/1287-offerte-meekijker.sql:5` | `webofferte/webofferte.mjs` |
| `offerte_link` | Persoonlijke link: offerte, adres, SHA-256 van het token, ingetrokken | `migraties/1320-offerte-link.sql:8` | `webofferte/link.mjs`, `webofferte/linkcode.mjs` |
| `offerte_link_toestel` | Toestellen die een link kennen: SHA-256 van het cookie, verloopt | `migraties/1320-offerte-link.sql:19` | `webofferte/link.mjs` |
| `offerte_link_poging` | Pogingen met een adres, gelukt of niet | `migraties/1320-offerte-link.sql:27` | `webofferte/link.mjs` |
| `offerte_link_bezoek` | Elk bezoek: tijd, IP, user-agent | `migraties/1320-offerte-link.sql:34` | `webofferte/link.mjs` |
| `offerte_link_code` | De lopende code per link: hash, geldig tot, pogingen | `migraties/1322-offerte-link-code.sql:8` | `webofferte/linkcode.mjs` |
| `offerte_link_mail` | Elke code-mail per link: stand en korte reden | `migraties/1322-offerte-link-code.sql:15` | `webofferte/linkcode.mjs` |

## Kolommen die deze module aan andere tabellen toevoegde

| Kolom | Wat | Migratie |
|---|---|---|
| `gebruiker.rol` = `klant` | De rol klant | `migraties/1189-klantportaal.sql:9-10` |
| `werkitem.bron` = `klant` | Een ticket uit het portaal | `migraties/1189-klantportaal.sql:12-13` |
| `klant.demo` | Democlant; de rondes slaan hem over | `migraties/1189-klantportaal.sql:18` |
| `sessie.adres` | Een sessie hoort bij één adres | `migraties/1213-klant-login.sql:23` |
| `projectdoc.voor_klant` | Deze login mag de klant zien | `migraties/1220-projectdoc-plekken.sql:22` |
| `projectstap.klant_houder`, `projectstap_opmerking.voor_klant`, `werkbericht` soort `portaal` | Actiehouder bij de klant, comment voor de klant, bericht in het portaal | `migraties/1222-mijn-gesprek.sql:12-15` |
| `klant.portaal_alleen_offertes` | Het portaal alleen voor offertes en contracten | `migraties/1242-klant-alleen-offertes.sql:4` |
| `klant_document.html` | De HTML naast de PDF | `migraties/1246-klant-document-html.sql:4` |
| `care_contract.rapport_maanden`, `gebruiker.nieuwsbrief` | Voorkeuren van de klant | `migraties/1310-care-maand-en-mail.sql:9`, `migraties/1310-care-maand-en-mail.sql:37` |
| `projectdoc.bewaakt`, `werkitem.klant_titel`, `werkitem.klant_ziet` | Bewaakt zonder melding, titel voor de klant, intern werk verbergen | `migraties/1319-mijndzt-klopt.sql:5-7` |

## Alleen gelezen uit andere modules

`klant`, `project`, `projectfase`, `projectstap`, `projectstap_opmerking`, `werkitem`, `werkbericht`, `gebruiker`, `rol_permissie`, `offerte`, `offerte_versie`, `care_contract`, `werk_terugkerend`, `factuur`, `klant_document`, `oplevering`, `projectdoc`, `projectdoc_tekening`, `projectdoc_pin`, `projectdoc_vervanging`, `apparaat`, `apparaat_melding`, `feature_flag`, `audit_event` (ook als teller) (`klantportaal/routes.mjs:250-388`, `klantportaal/routes.mjs:546`). Geschreven in andere tabellen: `werkitem` via `maakTicket`, `werkbericht`, `projectstap_opmerking`, `inbox` via `inbox_meld`, `gebruiker` (nieuw klantaccount, `actief`, `nieuwsbrief`), `care_contract.rapport_maanden`, `offerte.geldig_tot`, `sessie`.

## Eenheden en vaste afspraken

- Bedragen in centen: `netto_cent`, `totaal_cent`, `open_cent` (`klantportaal/routes.mjs:267`, `klantportaal/routes.mjs:306`), `basis_cent` en `eenmalig_cent` (`webofferte/webofferte.mjs:44`, `webofferte/webofferte.mjs:116`). In `version.json` staan euro's; de server rekent om (`webofferte/webofferte.mjs:44-45`).
- Tijd in minuten: `inbegrepen_min`, `gebruikt_min` (`klantportaal/routes.mjs:288`, `klantportaal/routes.mjs:295`).
- Datums als JJJJ-MM-DD in de tijd van Amsterdam (`klantportaal/routes.mjs:155`, `webofferte/webofferte.mjs:43`).
- Tokens, codes, cookies en herstelcodes alleen als SHA-256 (`klantportaal/login.mjs:90`, `webofferte/link.mjs:19`, `webofferte/webofferte.mjs:26`); geheimen van de code-app en wachtwoorden van logins versleuteld met de kluis (`klantportaal/login.mjs:137-139`, `klantportaal/routes.mjs:512`).
- Append-only en 7 jaar: `offerte_web`, `offerte_web_bestand`, `offerte_web_opmerking`, `offerte_web_besluit` (`migraties/1232-webofferte.sql:10`, `migraties/1232-webofferte.sql:75-99`); `offerte_link`, `offerte_link_bezoek`, `offerte_link_poging` (`migraties/1320-offerte-link.sql:48-57`); `offerte_web_upload` (`migraties/1253-webofferte-upload.sql:5`).

# Klanten: regels en grenzen

**Module:** [Klanten](klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module altijd afdwingt

- **Niet meesturen wat iemand niet mag zien.** Het profiel in Command laat velden weg op basis van de rechten (`zichtbaar`, `klanten/routes.mjs:40-44`, `klanten/routes.mjs:275`). De klantkaart van het team bouwt elk veld op uit een vaste lijst, nooit "alles behalve" (`klanten/team.mjs:4-6`) en stuurt nooit bedragen, facturen, deals, inkoop, het dossier, notities of mail (`klanten/team.mjs:12`).
- **Geld alleen voor de eigenaar.** Rechten die met `factuur.` beginnen houdt alleen het account van de eigenaar (`server.mjs:322`, `server.mjs:524`); facturen en het Care-bedrag op het profiel hangen aan `factuur.lezen` (`klanten/routes.mjs:294`, `klanten/routes.mjs:333`).
- **Nooit het agent-account** voor rapporten, de klantreis, de projectstand, de klantkaart van het team, profiel en contact bewaren, technisch contact en samenvoegen (`klanten/routes.mjs:301`, `klanten/routes.mjs:304`, `klanten/routes.mjs:312`, `klanten/routes.mjs:384`, `klanten/routes.mjs:393`, `klanten/routes.mjs:400`, `klanten/routes.mjs:407`, `klanten/team.mjs:67`, `klanten/documenten.mjs:48`).
- **Een stagiair ziet alleen zijn eigen klanten en werk** op de klantkaart van het team (`klanten/team.mjs:70-84`, `klanten/team.mjs:126`, `klanten/team.mjs:130`, `klanten/team.mjs:221-222`); geen tellingen, documentatie, offertes of team (`klanten/team.mjs:105`, `klanten/team.mjs:134`, `klanten/team.mjs:142`, `klanten/team.mjs:146`). Het tweede slot op `app.` laat hem alleen `werkklanten` en `werkklant` met `document`, `logo` en `feiten` (`server.mjs:334`).
- **Sloten per host.** Op de host van het portaal bestaan de routes `/api/werkklant` en `/api/werkklanten` voor iedereen met de rechten (`server.mjs:250`); `/api/klanten`, `/api/documenten` en `/api/nieuweklant` alleen voor de eigenaar, met uitzondering van de PDF bij een meeting (`server.mjs:278-279`, `server.mjs:288`, `server.mjs:307`, `server.mjs:1550`).
- **Wie is wie zonder gok.** Mail en afspraken horen alleen bij een klant als het adres of domein bij precies één klant hoort; algemene mailproviders en het eigen domein nooit als domein (`klanten/kern.mjs:4-7`, `klanten/kern.mjs:94-117`). Een Notion-project hoort alleen bij een locatie via een koppeling, nooit op naam (`klanten/routes.mjs:12-13`); voor de inkoop zie de laatste regel hieronder; todo's via het Gmail-gesprek (`klanten/routes.mjs:140-141`).
- **Alleen lezen naar buiten.** Er wordt niet naar Notion, Gmail of de agenda geschreven (`klanten/routes.mjs:2-3`); een rapport gaat niet naar de klant, Gmail of Notion (`klanten/documenten.mjs:8`); het logo nooit via een dienst van derden (`klanten/logo.mjs:2-3`).
- **Niet gelezen is niet leeg.** Notion of de CRM-tabellen niet gelezen geeft "niet gelezen" in plaats van een lege lijst (`klanten/routes.mjs:259`, `app.js:8936`); inkoop niet gelezen toont op het profiel "geen verbinding met Linear" (`app.js:8931`); de klantreis en de projectstand laten het profiel staan bij een fout (`klanten/routes.mjs:304`, `klanten/routes.mjs:314`).
- **Weghalen is zacht, behalve bij rapporten.** Contactpersonen en pagina's gaan weg met `weg = true` (`migraties/1216-crm.sql:7`, `klanten/crm-schrijf.mjs:115`); samenvoegen verwijdert niets (`klanten/routes.mjs:380-381`). Een rapport verwijderen is definitief (`klanten/documenten.mjs:8`, `klanten/documenten.mjs:87`).
- **Twee schrijvers op een rapport.** `row_version` houdt twee schrijvers uit elkaars werk (409) (`klanten/team.mjs:285`, `klanten/team.mjs:288-290`).
- **Een aanmaak op een klik.** Nieuwe klant? maakt nooit zelf een klant; alleen de klik van de eigenaar (`klanten/nieuw.mjs:8`).
- **De inkoop op het profiel volgt de regels van `klanten/inkoop.mjs`.** Dat bestand hoort sinds het besluit van Losseny van 21 december 2026 bij de module orders-en-po. Zijn regels (Linear alleen lezen, inkoop bij een project via een id en nooit op naam, niet gelezen is `null`) staan nu in [regels en grenzen van orders-en-po](../../sales/orders-en-po/regels-en-grenzen.md) en in [ORD-04](../../sales/orders-en-po/functionaliteiten/overzicht/ord-04-signalen-let-op.md). Het profiel roept de functies aan (`klanten/routes.mjs:26`, `klanten/routes.mjs:298`; KLA-07).

## Idempotentie

- Elke `POST`, `PUT` en `DELETE` loopt door de mutatielaag van de server met een Idempotency-Key (`server.mjs:1134-1141`, `server.mjs:1634-1635`).
- Dezelfde PDF bij dezelfde klant geeft het bestaande rapport (`klanten/documenten.mjs:72-73`, `migraties/1021-klant-document.sql:19`).
- Een signaal dat al afgehandeld is, geeft 409; Nee een tweede keer verandert niets (`klanten/nieuw.mjs:145`, `klanten/nieuw.mjs:187`).
- De import en de verhuizing van het CRM mogen opnieuw draaien (`klanten/crm-db.mjs:61-62`, `klanten/crm-db.mjs:86`).

## Audit

| Actie | Wanneer | Vindplaats |
|---|---|---|
| `klant.aangemaakt` | een klant aangemaakt (route of signaal) | `server.mjs:837`, `klanten/nieuw.mjs:160` |
| `klant.gewijzigd` | klantgegevens gewijzigd | `server.mjs:873` |
| `klant.profiel` | profiel bijgewerkt | `klanten/crm-schrijf.mjs:103` |
| `klant.contact`, `klant.contact_weg` | contactpersoon bewaard of weggehaald | `klanten/crm-schrijf.mjs:117`, `klanten/crm-schrijf.mjs:127`, `klanten/crm-schrijf.mjs:137`, `klanten/crm-schrijf.mjs:142` |
| `klant.samengevoegd` | klanten samengevoegd | `klanten/routes.mjs:388` |
| `document.opgeslagen`, `document.verwijderd`, `document.zicht` | rapport erin, eruit of zicht gezet | `klanten/documenten.mjs:76`, `klanten/documenten.mjs:89`, `klanten/team.mjs:272` |
| `klant_document.bewerkt` | rapport als webpagina opgeslagen | `klanten/team.mjs:292` |
| `klant.signaal_nee`, `project.aangemaakt`, `werk.klant` | Nieuwe klant?: nee, project gemaakt, ticket kreeg een klant | `klanten/nieuw.mjs:188`, `klanten/nieuw.mjs:171`, `klanten/nieuw.mjs:177` |

In audit en log alleen ids, codes en tellingen, geen namen of adressen (`server.mjs:837`, `klanten/nieuw.mjs:10`, `klanten/routes.mjs:15`, `klanten/documenten.mjs:8`).

## Privacy

- Vrije notities uit het profiel alleen voor `deal.schrijven`, omdat er iets persoonlijks over een contactpersoon in kan staan (`klanten/routes.mjs:6-9`).
- Mail zonder privé (`mail_weging.prive`), spam, prullenbak of verwijderd (`klanten/routes.mjs:121`); van een gedeeld adres noemt het profiel alleen "een contactadres" (`klanten/routes.mjs:426`).
- Toegang op afstand alleen soort en ID, nooit login of wachtwoord (`klanten/team.mjs:233`); projectdocumentatie op de kaart nooit IP of login (`klanten/team.mjs:140-141`).
- Van meetings alleen de datum, nooit titel, tekst of privé (`klanten/team.mjs:137-139`).

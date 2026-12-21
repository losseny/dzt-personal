# KTH-18 Prijsaanvragen per leverancier als concept

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na Ja op KTH-17 haalt de calculator (een model zonder gereedschap) de artikelen en vragen uit de mail van de klant. De code bouwt per leverancier één prijsaanvraag met het offertenummer in het onderwerp, zet die als concept in Gmail via DZT Mail en maakt zo nodig het offertedossier aan. Versturen doet de eigenaar zelf.
- **Stand in v1:** aan zodra er een opdracht van de soort `prijsaanvraag` in `kantoor_open` staat en de motor loopt (`kantoor/motor.mjs:852-868`); vlak voor het schrijven moet het beleid `prijsaanvraag` nog op `aan` staan (`kantoor/prijsaanvraag.mjs:201-202`). `[gecontroleerd]`.
- **Wie:** de eigenaar via de knop; DZT Mail wordt aangeroepen als de eigenaar (`kantoor/motor.mjs:862`).
- **Schermen:** geen eigen scherm; de uitkomst komt als bericht van de calculator in het Kantoor (`kantoor/motor.mjs:865`). De concepten staan in Gmail; het dossier op de offerte (KTH-01).
- **Routes, functie of taak:** `kantoorTik`, tak `prijsaanvraag` (`kantoor/motor.mjs:852-868`); `maakPrijsaanvragen` (`kantoor/prijsaanvraag.mjs:193-264`); `prijsPrompt` (`kantoor/prijsaanvraag.mjs:62-82`); `keurPrijsaanvraag` (`kantoor/prijsaanvraag.mjs:94-116`); `zorgDossier` (`kantoor/prijsaanvraag.mjs:179-191`); `onderwerpVan` (`kantoor/prijsaanvraag.mjs:119`); `prijsTekst` (`kantoor/prijsaanvraag.mjs:122-129`).
- **Regels:**
  - Daglimiet van het Kantoor (`kantoor/motor.mjs:855-861`).
  - De mailactie bestaat, staat op `gepland` (al `gedaan` geeft een vaste zin zonder iets te doen), het beleid staat op `aan` en het gesprek is niet privé; anders krijgt de mailactie een stand en code (`kantoor/prijsaanvraag.mjs:194-203`). Zonder klant niets (`kantoor/prijsaanvraag.mjs:204`).
  - Het model krijgt alleen het eigen deel van de inkomende mails van de klant, samen hooguit 12000 tekens (`kantoor/prijsaanvraag.mjs:208-210`); model `sonnet`, twee minuten (`kantoor/prijsaanvraag.mjs:193`).
  - Keuring: 1 tot 15 artikelen; elk typenummer en aantal staat letterlijk in de mail van de klant; het merk ook als het er is; geen klantwoorden, bedragen, links, plaatsen of eigennamen in omschrijving en typenummer; vragen die niet door de keuring komen vallen weg, hooguit vijf van hooguit 300 tekens (`kantoor/prijsaanvraag.mjs:97-115`). De klantwoorden komen uit de namen en domeinen van wie er schreef (`kantoor/prijsaanvraag.mjs:58-60`); `LOCATIE` is een vast patroon (`kantoor/prijsaanvraag.mjs:86`).
  - Het dossier: de concept-offerte bij dit gesprek, of een nieuwe met een nummer uit de gewone reeks (`nieuweOfferte`, module sales) en de streefdatum vijf werkdagen na de eerste mail van de klant (`kantoor/prijsaanvraag.mjs:179-191`).
  - Per leverancier uit `LEVERANCIERS`: een leverancier met eigen merken alleen als een artikel dat merk heeft (`kantoor/prijsaanvraag.mjs:222`); het adres moet in de eigen mailgeschiedenis staan of van hun eigen contactpagina komen (`kantoor/prijsaanvraag.mjs:224-228`); geen tweede prijsaanvraag met een van deze artikelen sinds de aanvraag, in verzonden mail of concepten; geen tweede rij in het dossier (`kantoor/prijsaanvraag.mjs:229-236`); geen klantwoord of plaats in onderwerp en tekst (`kantoor/prijsaanvraag.mjs:238-240`).
  - Het onderwerp is "Prijsaanvraag" met merk en hooguit twee typenummers plus `[<offertenummer>]` (`kantoor/prijsaanvraag.mjs:119`); daarmee koppelt het dossier verzending en antwoord (KTH-04, KTH-05).
  - Het concept gaat via `maakNieuweMail` van het Kantoor met een sleutel per actie en leverancier (`kantoor/motor.mjs:863`, `kantoor/prijsaanvraag.mjs:242`) en wordt teruggelezen: concept, onderwerp, ontvanger en de huidige versie in Gmail (`kantoor/prijsaanvraag.mjs:244-246`). Daarna een rij in `offerte_inkoop` met `draft_id` en de stand `concept` (`kantoor/prijsaanvraag.mjs:248`, `migraties/510-offertedossier.sql:19`).
  - De mailactie krijgt `gedaan`, `onbekend` of `mislukt` met een code (`kantoor/prijsaanvraag.mjs:254-257`). Nooit versturen (`kantoor/prijsaanvraag.mjs:15`).
- **Gegevens:** leest `mail_actie`, `mail_threads`, `mailboxes`, `mail_weging`, `mail_actie_beleid`, `mail_messages`, `mail_drafts`, `offerte_inkoop`, `offerte`; schrijft `mail_actie`, `offerte` (via `nieuweOfferte` en de streefdatum), `offerte_inkoop`, `kantoor_teller`.
- **Toets:** `kantoor/toets-prijsaanvraag.mjs:57-90` (keuren), `kantoor/toets-prijsaanvraag.mjs:247-334` (de klik tegen de database).
- **Zekerheid:** `[gecontroleerd]`. De lijst `LEVERANCIERS` (`kantoor/leveranciers.mjs`, module kantoor-motor) is niet gelezen; namen in commentaar en voorbeeld van `kantoor/prijsaanvraag.mjs:118` en `kantoor/prijsaanvraag.mjs:121` niet overgenomen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakPrijsaanvragen` | `kantoor/prijsaanvraag.mjs:193` |
| `prijsPrompt`, `keurPrijsaanvraag`, `klantWoorden`, `losIn` | `kantoor/prijsaanvraag.mjs:62`, `kantoor/prijsaanvraag.mjs:94`, `kantoor/prijsaanvraag.mjs:58`, `kantoor/prijsaanvraag.mjs:90` |
| `zorgDossier`, `onderwerpVan`, `prijsTekst` | `kantoor/prijsaanvraag.mjs:179`, `kantoor/prijsaanvraag.mjs:119`, `kantoor/prijsaanvraag.mjs:122` |
| `kantoorTik` tak `prijsaanvraag` | `kantoor/motor.mjs:854` |

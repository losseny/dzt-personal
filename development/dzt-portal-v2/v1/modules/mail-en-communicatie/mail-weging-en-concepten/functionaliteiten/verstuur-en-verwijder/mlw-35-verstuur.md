# MLW-35 Verstuur: één concept versturen op de eigen klik

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar verstuurt één Gmail-concept uit de stapel. Het scherm vraagt eerst een bevestiging en telt tien seconden af met Ongedaan; pas daarna gaat er één verzoek naar de server. De server leest het concept vers uit Gmail, vergelijkt het met wat de kaart toonde, verstuurt met één aanroep en leest terug of het in Verzonden staat.
- **Stand in v1:** aan (`mail/routes.mjs:543-552`). Dit is het enige bestand met een Gmail-verzendaanroep; `toets.mjs` faalt als die elders opduikt of als een ander bestand dan de route en de server `verstuur.mjs` kent (`mail/verstuur.mjs:6-7`, `toets.mjs:1805-1818`). `[gecontroleerd]`.
- **Wie:** alleen een echte gebruikerssessie via Cloudflare Access van de eigenaar van de mailbox; lokaal geweigerd (`mail/verstuur.mjs:64-66`, `server.mjs:1595`). Een eigen Google-toestemming van de soort `verstuur` (`mail/verstuur.mjs:41-43`, `mail/verstuur.mjs:72`). Het agent-account heeft deze route niet (`server.mjs:380-382`).
- **Schermen:** Command, Verstuur in de stapel (`app.js:4953`); het portaal (`portaal/portaal.js:2007`); DZT Sales (`sales/schermen.js:2116`, module offertes); het losse venster (`mailclient/scherm.js:270`, module mail-kern).
- **Routes, functie of taak:** `POST /api/v1/concepten/:id/verstuur` (`mail/routes.mjs:543-552`); `verstuur` (`mail/verstuur.mjs:63-114`), `maakVerstuurder` (`mail/verstuur.mjs:40-54`, gemaakt in `server.mjs:1725`).
- **Regels:**
  - Invoer: id en bericht-id volgens `geldigId`, een hash van 64 hexadecimale tekens (`mail/verstuur.mjs:67`).
  - Idempotent: dezelfde sleutel geeft het eerste antwoord, een andere concept-id met dezelfde sleutel `sleutel_conflict` (`mail/verstuur.mjs:68-71`).
  - Vers uit Gmail: hetzelfde bericht, een ontvanger en de hash gelijk aan de kaart, anders `gewijzigd` (`mail/verstuur.mjs:73-77`).
  - Geen open vakken zoals "[levertijd]" (`mail/verstuur.mjs:78-79`).
  - Geen tweelingadres; een nieuw adres is alleen een waarschuwing in het scherm (`mail/verstuur.mjs:80-83`, MLW-39).
  - Antwoordde hij na het concept al zelf in het gesprek, dan `al_beantwoord`, tenzij `toch: true` na een tweede bevestiging (`mail/verstuur.mjs:84-85`).
  - Onder één slot per persoon: één keer per concept en hooguit `DAG_PLAFOND` (40) per dag, dan een rij `bezig` (`mail/verstuur.mjs:35`, `mail/verstuur.mjs:86-95`).
  - Eén aanroep `drafts/send` met 60 seconden; daarna teruglezen: `verstuurd` alleen met het label SENT, anders `onbekend`; een zekere weigering van Google is `mislukt`. Geen automatische nieuwe poging (`mail/verstuur.mjs:47-49`, `mail/verstuur.mjs:97-108`).
  - Een databasefout na het versturen verbergt de uitkomst niet; de rij blijft dan op `bezig` (`mail/verstuur.mjs:109-111`).
  - Elke weigering krijgt een vaste status en uitleg (`mail/routes.mjs:548-550`, `mail/routes.mjs:88-106`). In log en tabel alleen id's en codes (`mail/verstuur.mjs:23`, `mail/verstuur.mjs:57`).
- **Gegevens:** schrijft `mail_verstuurd` (`migraties/136-mail-verstuur.sql:5-18`); leest `mail_messages`, `mail_threads`, `mailbox_grants`, `klant_contact`.
- **Toets:** `mail/toets.mjs:3252` (Verstuur); `toets.mjs:1805-1818` (één verzendbestand).
- **Zekerheid:** `[gecontroleerd]`. `toegang` (`drive.mjs`), `SOORTEN` (`agenda.mjs`) en `heeftGeheim` zijn hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `verstuur`, `maakVerstuurder`, `DAG_PLAFOND` | `mail/verstuur.mjs:63`, `mail/verstuur.mjs:40`, `mail/verstuur.mjs:35` |
| De route en `VERSTUUR_REDEN` | `mail/routes.mjs:543`, `mail/routes.mjs:88` |
| De Access-controle | `server.mjs:1595` |

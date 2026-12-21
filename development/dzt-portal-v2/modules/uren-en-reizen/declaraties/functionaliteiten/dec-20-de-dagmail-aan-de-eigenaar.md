# DEC-20 De dagmail aan de eigenaar

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** hooguit één mail per dag aan het vaste adres van de eigenaar als er bonnen op zijn akkoord wachten of als de bundel van de maand nog wacht. De mail noemt per wachtende bon wie, datum, soort en bedrag, de link naar het scherm en waarom de bundel nog wacht.
- **Stand in v1:** achter de schakelaar `declaratie_bundel.aan` (beginwaarde `true`, `migraties/1321-declaratie-akkoord.sql:29-30`); uit geeft `schaduw` en er gaat niets weg (`declaraties/bundel.mjs:155`).
- **Wie:** het systeem, in de ronde (DEC-23). De ontvanger is `EIGENAAR` uit `server.mjs` en geen invoer (`server.mjs:2011`, `declaraties/bundel.mjs:11`).
- **Schermen:** geen scherm; de mail linkt naar `LINK` (`declaraties/bundel.mjs:25`).
- **Routes, functie of taak:** `dagmail` (`declaraties/bundel.mjs:125-143`), aangeroepen in `bundelRonde` (`declaraties/bundel.mjs:155`); versturen via `klantRelay` (`server.mjs:1760-1764`).
- **Regels:**
  - Wachtende bonnen: `akkoord = 'wacht'` en niet in een bundel buiten de schaduw, van iedereen (`declaraties/bundel.mjs:126-127`).
  - Niets wacht en de bundel is klaar of al verstuurd: geen mail (`niets`) (`declaraties/bundel.mjs:128`, `declaraties/bundel.mjs:154-155`).
  - Niet in de stille uren of de rust (`werkStil`): `stil` (`declaraties/bundel.mjs:129`, `push.mjs:107`).
  - De dag (Amsterdamse datum) wordt eerst vastgelegd in de instelling `declaratie_dagmail`; lukt dat niet omdat die dag er al staat, dan `al_gestuurd`. Mislukt het versturen, dan komt de volgende poging pas de dag erna (`declaraties/bundel.mjs:131-134`).
  - Geen omschrijving en geen bonbestand in de mail (`declaraties/bundel.mjs:135`, `declaraties/bundel.mjs:141`).
  - De reden van de bundel: aantal op wacht, in een week die nog niet is ingediend en als concept (`declaraties/bundel.mjs:136-138`).
  - De mail zegt dat een antwoord niet als akkoord telt (`declaraties/bundel.mjs:140`).
  - Het onderwerp noemt het aantal wachtende bonnen of "De declaratiebundel wacht" (`declaraties/bundel.mjs:141`).
  - In de teksten staan voornamen hard: `declaraties/bundel.mjs:137`, `declaraties/bundel.mjs:139` (namen niet overgenomen).
  - Uitkomst `dagmail_<stand>` van de relay (`declaraties/bundel.mjs:142`).
  - De relay leest het geheim `smtp-relay` pas bij versturen; zonder geldig geheim is de stand `mislukt` (`server.mjs:1761-1763`).
- **Gegevens:** leest `declaratie`, `gebruiker`, `declaratie_bundel`; schrijft `instelling` (sleutel `declaratie_dagmail`).
- **Toets:** `declaraties/toets.mjs:76-86` (geaccepteerd, geen bijlage, geen omschrijving, al gestuurd, stil).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dagmail` | `declaraties/bundel.mjs:125` |
| `LINK` | `declaraties/bundel.mjs:25` |
| `klantRelay` | `server.mjs:1760` |
| `werkStil` | `push.mjs:107` |

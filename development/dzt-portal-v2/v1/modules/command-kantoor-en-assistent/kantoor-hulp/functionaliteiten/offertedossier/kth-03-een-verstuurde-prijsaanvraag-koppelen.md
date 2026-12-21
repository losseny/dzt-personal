# KTH-03 Een verstuurde prijsaanvraag met de hand koppelen

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker plakt het gesprek van een prijsaanvraag die al verstuurd is zonder offertenummer in het onderwerp. Het systeem zet de leverancier als inkoopvraag in het dossier, met de stand wacht en de datum om op te volgen.
- **Stand in v1:** aan; geen flag (`kantoor/dossier.mjs:240-251`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` en editor van het postvak, zoals KTH-02 (`kantoor/dossier.mjs:222`, `kantoor/dossier.mjs:211-213`).
- **Schermen:** Sales, detail van een offerte in concept, de knop Koppel verstuurde prijsaanvraag (`sales/schermen.js:2231-2234`).
- **Routes, functie of taak:** `POST /api/offertes/:id/dossier` met `{ inkoopThread }` (`kantoor/dossier.mjs:221`, `kantoor/dossier.mjs:240-251`).
- **Regels:** dezelfde poorten als KTH-02 tot en met het vinden van het gesprek (`kantoor/dossier.mjs:222-230`). De leverancier is de eerste ontvanger van het eerste uitgaande bericht; zonder zo'n bericht 400 (`kantoor/dossier.mjs:241-243`). De naam komt uit `LEVERANCIERS` als het adres of het domein overeenkomt; anders wordt het domein (hooguit 60 tekens) als leverancier vastgelegd (`kantoor/dossier.mjs:245`, `kantoor/dossier.mjs:248`). De rij krijgt `stand = 'wacht'`, `verstuurd_op` en `opvolgen_op` = twee werkdagen later (`kantoor/dossier.mjs:246-248`). Dezelfde leverancier (adres) in hetzelfde dossier: 409 (`kantoor/dossier.mjs:247`, `kantoor/dossier.mjs:249`, `migraties/510-offertedossier.sql:26`). Audit `offerte.dossier_inkoop` met het id van de inkoopvraag (`kantoor/dossier.mjs:250`). Staan `klantThread` en `inkoopThread` allebei in het verzoek, dan geldt `klantThread` (`kantoor/dossier.mjs:227`, `kantoor/dossier.mjs:231`).
- **Gegevens:** leest `offerte`, `mail_threads`, `mail_messages`; schrijft `offerte_inkoop`.
- **Toets:** `kantoor/toets-dossier.mjs:158-174`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tak `inkoopThread` | `kantoor/dossier.mjs:240` |
| `LEVERANCIERS` (module kantoor-motor) | `kantoor/leveranciers.mjs`, import op `kantoor/dossier.mjs:22` |

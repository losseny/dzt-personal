# DEC-14 De opslag op doorbelaste bonnen

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een percentage dat bovenop het bedrag zonder btw komt als een bon aan de klant wordt doorbelast. Het staat in basispunten (1000 is 10 procent).
- **Stand in v1:** aan; zonder instelling is de opslag 0 (`declaraties.mjs:38-39`).
- **Wie:** lezen met `rit.overzicht` of `factuur.lezen` (`declaraties.mjs:143`); zetten met `tarief.schrijven` (`declaraties.mjs:145`), een recht dat alleen het account van de eigenaar houdt (`server.mjs:322`, `server.mjs:524`).
- **Schermen:** Command, Instellingen › Tarieven, de kaart Bonnen doorbelasten (`app.js:3172-3176`, `app.js:1986-1996`). Ritten en bonnen verwijst ernaar met `tarief.lezen` (`ritten/schermen.js:146`).
- **Routes, functie of taak:** `GET /api/bonopslag` (`declaraties.mjs:143`); `PUT /api/bonopslag` (`declaraties.mjs:144-150`); `bonOpslag` (`declaraties.mjs:39`).
- **Regels:**
  - `bp` is een geheel getal van 0 tot en met 10000 (`declaraties.mjs:146`); het scherm vraagt een percentage van 0 tot 100 en rondt af op basispunten (`app.js:1992-1994`).
  - De waarde staat in de instelling `bon_opslag` als `{ bp }`; een nieuwe waarde overschrijft de oude, zonder ingangsdatum (`declaraties.mjs:147`).
  - Logboek `instelling.bon_opslag` met de nieuwe waarde (`declaraties.mjs:148`).
  - De kaart zegt dat een bon zonder btw-bedrag niet meegaat (`app.js:1989`).
- **Gegevens:** leest en schrijft `instelling` (sleutel `bon_opslag`); schrijft `audit_event`.
- **Toets:** `toets.mjs:2222-2223`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bonOpslag` | `declaraties.mjs:39` |
| `GET` en `PUT /api/bonopslag` | `declaraties.mjs:143-150` |
| `bonOpslagKaart`, `tarievenTab` | `app.js:1986`, `app.js:3172` |

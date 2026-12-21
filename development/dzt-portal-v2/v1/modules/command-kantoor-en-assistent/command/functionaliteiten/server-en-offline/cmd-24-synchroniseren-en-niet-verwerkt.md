# CMD-24 Synchroniseren en Niet verwerkt

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de wachtrij gaat in volgorde naar de server, met de oorspronkelijke sleutel. Daarna worden de notities bijgewerkt. Wat de
  server weigert, komt bij Niet verwerkt en blijft op het toestel tot je het weggooit.
- **Stand in v1:** aan op app.
- **Wie:** de ingelogde gebruiker.
- **Schermen:** de netbalk ([CMD-25](cmd-25-de-netbalk-en-opnieuw-aanmelden.md)) en het venster Niet verwerkt (`misluktVenster`,
  `app.js:6434-6444`).
- **Routes, functie of taak:** `synchroniseer` (`app.js:6373-6411`); `GET /api/notities?sinds=` (`app.js:6395`).
- **Regels:**
  - Niet zolang nog niet zeker is wie er kijkt (`app.js:6374`).
  - Moment: bij online komen (`app.js:6445`), elke 30 s zolang er iets wacht of de stand niet online is (`app.js:6447`), bij terugkeer in
    de app (`app.js:6452-6460`) en na de start (`app.js:6491`).
  - Geen verbinding of verlopen aanmelding: stoppen (`app.js:6381-6382`).
  - Serverfout of 429: later opnieuw; na de vijfde poging naar Niet verwerkt (`app.js:6384-6385`).
  - Een weigering gaat naar `mislukt` met de fout en de tijd (`app.js:6387`); bij een geslaagde `POST` onthoudt de app het echte id
    (`app.js:6388`).
  - Na versturen: het scherm opnieuw, behalve als iemand typt of een venster open heeft; een notitie op een negatief id krijgt het echte
    id in het adres (`app.js:6406-6410`).
  - Na een geslaagde notitielezing ook klaarzetten ([CMD-26](cmd-26-klaarzetten-voor-onderweg.md), `app.js:6402`).
  - Niet verwerkt toont per item wat het was, de fout en de tekst, met Weggooien (`app.js:6436-6443`).
- **Gegevens:** IndexedDB `dzt-uren-<id>`: `wachtrij`, `mislukt`, `notities`, `cache` (`meta:notities_sinds`).
- **Toets:** geen toets gevonden in de gelezen delen `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `synchroniseer` | `app.js:6373-6411` |
| `netTel`, `misluktVenster` | `app.js:6412-6416`, `app.js:6434-6444` |
| Klok en gebeurtenissen | `app.js:6445-6460` |

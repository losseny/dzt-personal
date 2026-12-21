# VSL-14 Wachtwoorden en sleutels maskeren

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vóór de tekst van een stemnotitie naar het model gaat, vervangt de server wachtwoorden en sleutels door `[geheim 1]`, `[geheim 2]` en zo verder. De originelen blijven in `stem_notitie.geheimen`, alleen voor de maker (`stemnotitie/kern.mjs:32-35`).
- **Stand in v1:** aan; geen flag; puur (`stemnotitie/kern.mjs:10`). `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen; het resultaat is te zien in VSL-18.
- **Routes, functie of taak:** `maskeer` (`stemnotitie/kern.mjs:36-48`), aangeroepen in `stemRonde` (`stemnotitie/routes.mjs:86`).
- **Regels:**
  - Na een woord als wachtwoord, password, pin(code), toegangscode, wifi-code, api-key, token of secret met "is", "was", "wordt", ":" of "=" wordt de waarde gemaskeerd, ook losse cijfers of letters die erachter staan; een woord als "gewijzigd", "kwijt" of "niet" erna geldt niet als waarde (`stemnotitie/kern.mjs:21-23`).
  - Zonder woord ervoor: reeksen die op bekende sleutels lijken (`sk-`, `ghp_` en verwanten, `xox`, `AKIA`, een JWT) en reeksen van 32 of meer tekens met letters en cijfers (`stemnotitie/kern.mjs:24-26`, `stemnotitie/kern.mjs:45`).
  - Wachtwoordachtige reeksen van 8 tot 64 tekens met kleine letter en cijfer plus hoofdletter of leesteken (`stemnotitie/kern.mjs:27-29`, `stemnotitie/kern.mjs:46`).
  - Niet gemaskeerd: IP-adressen, URL's, e-mailadressen, MAC-adressen (`GEEN_REEKS`) en serienummers in hoofdletters en cijfers; dat is een keuze van 29 oktober 2026 (`stemnotitie/kern.mjs:28-30`, `stemnotitie/kern.mjs:9`).
  - Dezelfde waarde twee keer krijgt hetzelfde nummer (`stemnotitie/kern.mjs:38-43`).
  - Ook de notitie zelf krijgt de gemaskeerde tekst (die gaat naar dossier en Notion) (`stemnotitie/routes.mjs:106-107`, `stemnotitie/kern.mjs:122`; `stemnotitie/fase0-bewijs.md:11`).
- **Gegevens:** schrijft `stem_notitie.geheimen` (jsonb) bij het verwerken (`stemnotitie/routes.mjs:113-115`).
- **Toets:** `stemnotitie/toets.mjs:10-21` (maskeren en wat niet), `stemnotitie/toets.mjs:121` (de payload naar het model).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maskeer`, `NA_WOORD`, `SLEUTEL`, `REEKS`, `GEEN_REEKS` | `stemnotitie/kern.mjs:36`, `stemnotitie/kern.mjs:23`, `stemnotitie/kern.mjs:26`, `stemnotitie/kern.mjs:29`, `stemnotitie/kern.mjs:30` |

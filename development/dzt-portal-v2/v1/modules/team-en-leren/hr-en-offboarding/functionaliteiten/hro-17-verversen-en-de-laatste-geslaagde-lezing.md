# HRO-17 Verversen en de laatste geslaagde lezing

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar leest de Notion-pagina opnieuw met de knop Ververs. De laatste geslaagde lezing blijft bewaard; mislukt een lezing, dan blijft die staan met de fout en het tijdstip erbij.
- **Stand in v1:** aan.
- **Wie:** alleen de eigenaar.
- **Schermen:** Command `#offboarding`: knop Ververs (`offboarding/scherm.js:96`), de regel "Notion gelezen ..." met een eventuele fout (`offboarding/scherm.js:99-101`), een melding na verversen (`offboarding/scherm.js:162`).
- **Routes, functie of taak:** `GET /api/offboarding?ververs=1` (`offboarding/routes.mjs:81-91`); `ververs` (`offboarding/routes.mjs:46-66`); `foutTekst` (`offboarding/kern.mjs:34-43`).
- **Regels:**
  - Zonder bewaarde lezing leest `GET` vanzelf, behalve binnen 5 minuten na een mislukte poging (`offboarding/routes.mjs:84-86`).
  - Eén lezing tegelijk; de ronde en de knop delen hem (`offboarding/routes.mjs:23`, `offboarding/routes.mjs:47`).
  - Zonder Notion-sleutel: `geen_sleutel`, geen fout 500 (`offboarding/routes.mjs:48`, `offboarding/routes.mjs:88`).
  - Een geslaagde lezing schrijft alleen als de rij sinds het begin van de lezing niet is veranderd (bijvoorbeeld door een vinkje) (`offboarding/routes.mjs:49`, `offboarding/routes.mjs:53-55`).
  - Een mislukte lezing zet alleen de fout (code tot 40 tekens, tijdstip, bij `periode_onbekend` de kop) en laat model en tijdstip van de laatste geslaagde lezing staan (`offboarding/routes.mjs:58-61`); in het log alleen de code (`offboarding/routes.mjs:62`).
  - De foutteksten noemen onder meer een ontbrekende sleutel, 401, 403, 404, 429 en 5xx van Notion en een kop zonder weeknummer of datum (`offboarding/kern.mjs:34-43`).
  - Het scherm wacht bij verversen tot 40000 ms (`offboarding/scherm.js:152`); staat er al een stand, dan blijft die bij een fout staan (`offboarding/scherm.js:157`).
- **Gegevens:** leest en schrijft `instelling` (sleutel `offboarding`).
- **Toets:** `offboarding/toets.mjs:194`, `offboarding/toets.mjs:256-275`, `offboarding/toets.mjs:282`, `offboarding/toets.mjs:309`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ververs`, `leesStand`, `bewaar`, `foutTekst` | `offboarding/routes.mjs:46`, `offboarding/routes.mjs:41`, `offboarding/routes.mjs:43`, `offboarding/kern.mjs:41` |

# LRN-29 Een losse opdracht beoordelen

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de beoordelaar ziet per opdracht elke deelnemer met zijn stand; een tik opent de antwoorden naast de antwoordrichting en het AI-advies. Hij keurt goed of stuurt terug, met een opmerking over het geheel en of per vraag.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** de beoordelaars op e-mail in de code en de eigenaar (die ziet alle opdrachten, `learning/routes.mjs:98`); nooit het eigen werk en nooit de agent (`learning/routes.mjs:621`, `learning/routes.mjs:627`, RLS `keuren`, `migraties/993-learning-extra.sql:31-32`).
- **Schermen:** de kaarten per opdracht (`learning.js:789-795`); `#keur/<opdracht>/<gebruiker>` (`learning.js:796-818`).
- **Routes, functie of taak:** `POST /api/learning` met `extrakeur` (`learning/routes.mjs:617-630`); de beoordelaarskant via `extraKeuren` (`learning/routes.mjs:233-244`).
- **Regels:** alleen een ingeleverde opdracht; status `goed` of `terug`; opmerking hooguit 2000 tekens, per vraag hooguit 1000; bij terug een opmerking van minstens drie tekens in het geheel of bij een vraag (`learning/routes.mjs:622-628`). Een trigger meldt de uitkomst in de inbox van de deelnemer (`migraties/1105-inbox-breed.sql:50-61`).
- **Gegevens:** schrijft `learning.extra`.
- **Toets:** `learning/toets.mjs:559`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'extrakeur'`, `extraKeuren` | `learning/routes.mjs:617`, `learning/routes.mjs:233` |
| `keurScherm`, `extraKeurKaarten` | `learning.js:796`, `learning.js:789` |

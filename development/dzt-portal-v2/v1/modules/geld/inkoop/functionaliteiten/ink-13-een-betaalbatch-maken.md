# INK-13 Een betaalbatch maken (pain.001)

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van de gekozen facturen die klaar zijn maakt de server een of meer SEPA-bestanden (pain.001.001.09). De browser downloadt
  ze; de eigenaar uploadt en tekent zelf in de bank. Het portaal betaalt niets.
- **Stand in v1:** aan.
- **Wie:** `factuur.lezen` en `factuur.betaling` (`inkoop/inkoop.mjs:338`).
- **Schermen:** Geld › Inkoop: selectie per rij of "alles in deze lijst", Kies alles wat klaar is, uitvoerdatum, Controleer en maak
  batch; daarna een controlevenster met per betaling de leverancier, het bedrag en het IBAN groot in beeld; daaronder Klopt, batch maken
  (`sales/schermen.js:1804-1818`, `sales/schermen.js:1620-1633`, `sales/schermen.js:1771-1791`).
- **Routes, functie of taak:** `POST /api/inkoopbatch` (`inkoop/inkoop.mjs:337-365`); `betalingen`, `splits`, `pain001`
  (`inkoop/batch.mjs:46-96`).
- **Regels:**
  - 1 tot 200 gehele ids (`inkoop/inkoop.mjs:340`).
  - Uitvoerdatum vandaag of later (Amsterdam) (`inkoop/inkoop.mjs:343`).
  - Alles gaat van de rekening van de eerste entiteit (`dzt`); de entiteit op de rij is alleen informatie. Zonder eigen IBAN 409
    (`inkoop/inkoop.mjs:341-345`).
  - Elke id moet een zichtbare rij zijn, anders 404; elke rij moet klaar zijn (INK-11), anders 409 met per id de reden
    (`inkoop/inkoop.mjs:347-350`).
  - Een factuur die al in een eerder betaalbestand zat (gezocht in `audit_event`, actie `inkoop.batch`) geeft 409, tenzij `opnieuw`;
    het scherm vraagt dan "Toch opnieuw?" (`inkoop/inkoop.mjs:351-355`, `sales/schermen.js:1779-1783`).
  - Een creditnota wordt verrekend met een factuur van dezelfde leverancier in de selectie met de vroegste vervaldatum waar hij in past;
    zonder zo'n factuur `credit_zonder_factuur`; verrekend tot nul `verrekend_nul`. Die komen in `niet` (`inkoop/batch.mjs:46-58`).
  - Omschrijving: een Nederlands betalingskenmerk van 16 cijfers gaat gestructureerd mee (alleen zonder verrekening); anders het kenmerk
    of "Factuur <nummer>", bij verrekening met de creditnummers erbij (`inkoop/batch.mjs:22`, `inkoop/batch.mjs:59-63`).
  - Splitsen onder het maximum (uit het verzoek of uit de instelling); een betaling boven het maximum krijgt een eigen bestand met
    `boven_max` (`inkoop/batch.mjs:69-78`, `inkoop/inkoop.mjs:359`).
  - Bestandsnaam `inkoop-dzt-<datum>-<n>.xml`, bericht-id `DZT-<tijdstempel>-<n>` (`inkoop/inkoop.mjs:358-362`).
  - In het bestand: één opdracht per factuur, `BtchBookg` false, bedragen uit centen (BigInt), alleen SEPA-tekens; BIC alleen bij een
    eigen IBAN met bankcode `ABNA`, anders `NOTPROVIDED` (`inkoop/batch.mjs:24-28`, `inkoop/batch.mjs:81-96`).
  - De status verandert niet (`inkoop/inkoop.mjs:336`). Audit `inkoop.batch` met de ids en het aantal bestanden
    (`inkoop/inkoop.mjs:363`).
- **Gegevens:** leest `inkoopfactuur`, `inkoop_leverancier`, `instelling`, `audit_event`; schrijft `audit_event`.
- **Toets:** `inkoop/toets.mjs:23-59` (puur), `inkoop/toets.mjs:340-366` (route).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/inkoopbatch'` | `inkoop/inkoop.mjs:337` |
| `betalingen`, `splits`, `pain001` | `inkoop/batch.mjs:46`, `inkoop/batch.mjs:69`, `inkoop/batch.mjs:81` |
| `batchControle`, `maakBatch` | `sales/schermen.js:1620`, `sales/schermen.js:1771` |

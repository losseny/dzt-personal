# Geheimen en koppelingen: toetsen

**Module:** [Geheimen en koppelingen](geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `toets.mjs` | ja (`package.json:18`) | De rechten op `GET /api/koppelingen` en `GET /api/notiondeals` in de tabel van rechten (`toets.mjs:358-359`); lezen en automatisch koppelen met een nep-Notion, de vrije titels, met de hand koppelen, 409 bij een dubbele externe pagina, 400 bij een onbekend id, de keuzelijst van kansen en opnieuw lezen dat bestaande koppelingen laat staan (`toets.mjs:1493-1509`); `teWeg` (`toets.mjs:1512-1519`); `ruimOp` en `haalNieuwste` met nep-HTTP (`toets.mjs:1520-1538`) |
| `koppeling.mjs --toets` | ja (`package.json:18`) | `normaliseer`, `exacteParen`, stoppen na tien keer 429 en de fout bij geen JSON (`koppeling.mjs:169-186`) |
| `geheimen.mjs --toets` | nee: het commando staat niet in `package.json` | Een ongeldige naam, bewaren, versleuteld op schijf, teruglezen, verwijderen, een lege waarde en het lezen van een bestaand geheim als het er is (`geheimen.mjs:90-108`). De toets heeft Windows nodig |
| `portaal/toets.mjs`, `orders/toets.mjs`, `sales/toets.mjs` | niet nagegaan | `GET /api/notiondeals` komt voor in een lijst van routes (`portaal/toets.mjs:26`, `orders/toets.mjs:327`) en in een nepantwoord (`sales/toets.mjs:133`); wat de blokken beweren is niet gelezen |
| `klanten/toets-crm.mjs` | niet nagegaan | importeert `leesNotionBron` (`klanten/toets-crm.mjs:11`); niet gelezen |

De server krijgt in `toets.mjs` een nep-Notion en een vaste sleutel mee (`toets.mjs:204`); de back-uptoets vervangt `toegang`, `zorgVoorMap`, `upload` en `ruimOp` door nepfuncties (`toets.mjs:1540`).

Wat de toetsen niet dekken, voor zover te zien in de gelezen blokken: `meldAan`, `toegang`, `zorgVoorMap`, `upload` en `uploadBestand`, `lijstMetPad` en `ruimCodeOp` zelf; `heeftGeheim` en `stempelGeheim`; de tien sleutelscripts en `scripts/sleutel-mcp.mjs` (de herkenning met een proefgeheim staat wel in `scherm/toets.mjs:322`, `werk/toets.mjs:343` en `orders/toets.mjs:394`; die blokken zijn niet gelezen); het scherm Koppelingen in een browser; de tak van `POST /api/koppelen` met de vlag `crm.postgres` aan in `toets.mjs` (of `klanten/toets-crm.mjs` die dekt is `[onbekend]`); `haalNieuwste` met `naar`.

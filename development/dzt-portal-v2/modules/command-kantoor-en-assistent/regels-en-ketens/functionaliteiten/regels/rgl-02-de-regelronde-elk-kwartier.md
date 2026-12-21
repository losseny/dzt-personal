# RGL-02 De regelronde elk kwartier

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk kwartier loopt de ronde `regels`. Per actieve regel zoekt de trigger zijn treffers. Een nieuwe treffer opent een rij in `regel_treffer`; een bestaande wordt bijgewerkt; wat niet meer geldt gaat dicht. Een regel in de schaduw telt wat hij zou vangen zonder rij op Open.
- **Stand in v1:** achter de flag `regels` (beginwaarde true, `migraties/1042-regels.sql:22-24`); met de flag uit geeft de ronde `uit` (`regels/routes.mjs:60`). `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen scherm; de stand van de ronde staat in Instellingen › Achtergrond (achtergrondregister, module Platform).
- **Routes, functie of taak:** taak `regels`, `elke('regels', 15 * 60e3, regels)` (`server.mjs:2287-2288`), plus één ronde 45 seconden na de start (`server.mjs:2289`); functie `regelRonde` (`regels/routes.mjs:59-94`). Soort `regel` in `SOORT` (`achtergrond.mjs:44`).
- **Regels:**
  - Alleen regels met stand `aan` of `schaduw` tellen (`regels/routes.mjs:62`).
  - Alleen de bronnen die een actieve regel nodig heeft worden gelezen; een bron die faalt wordt `null` en logt alleen een code (`regels/routes.mjs:63-68`).
  - Een trigger die `null` teruggeeft (bron niet gelezen) opent en sluit niets (`regels/routes.mjs:72`).
  - Openen of bijwerken met `ON CONFLICT (regel, sleutel)`: titel tot 200 en zin tot 400 tekens (`regels/routes.mjs:75-82`).
  - Hysterese: heropent een dichte treffer binnen 24 uur, dan blijft `keer` gelijk (geen nieuwe melding); daarna `keer + 1` en een nieuwe `eerst_op` (`regels/routes.mjs:77-79`).
  - Een weggeveegde treffer (`weg`) blijft `weg` zolang hij geldt (`regels/routes.mjs:81`).
  - Wat een regel niet meer vangt, gaat op `dicht` met `dicht_op` (`regels/routes.mjs:85-86`).
  - Treffers van een regel die uit staat of uit het bestand verdween gaan dicht, maar niet als de definitie fouten heeft (`regels/routes.mjs:88-90`).
  - Met fouten in de definitie geeft de ronde `{ status: 'fout', code: 'definitie_ongeldig' }`, nadat de geldige regels wel zijn gedraaid (`regels/routes.mjs:92`); anders `{ status: 'ok', open, nieuw, dicht }` (`regels/routes.mjs:93`).
  - De rij-id is `regel:` plus 16 tekens van een sha256 over regel en sleutel (`regels/kern.mjs:188`).
- **Gegevens:** schrijft `regel_treffer`; leest `feature_flag` en de bronnen van RGL-03 tot en met RGL-11.
- **Toets:** `regels/toets.mjs:134` (tegen het toetscluster), `regels/toets.mjs:193-260` (openen, geen dubbele treffer, hysterese, schaduw, onleesbare bron, kapotte definitie), `care/toets.mjs:80`, `orders/toets.mjs:1087`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `regelRonde` | `regels/routes.mjs:59` |
| `trefferId` | `regels/kern.mjs:188` |
| De taak `regels` | `server.mjs:2287-2289` |

# Regels en ketens: toetsen

**Module:** [Regels en ketens](regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `regels/toets.mjs` | ja (`package.json:18`); ook `npm run toets:regels` (`package.json:170`) | Keuring van de definitie (`regels/toets.mjs:14`); de triggers (`regels/toets.mjs:35-122`); de rijen op Open en de urgent-push (`regels/toets.mjs:124`); de ronde tegen het toetscluster: elke trigger tegen de CHECKs, openen, geen dubbele treffer, de route, hysterese, schaduw, onleesbare bron, kapotte definitie, toestellen uit de Uren-app, de echte werkstromen en de schakelaar uit (`regels/toets.mjs:134-340`) |
| `ketens/toets.mjs` | ja (`package.json:18`); ook `npm run toets:ketens` (`package.json:73`) | Kern (`ketens/toets.mjs:29`); de lezer (`ketens/toets.mjs:62`); toegang (`ketens/toets.mjs:88`); afvinken (`ketens/toets.mjs:101`, `ketens/toets.mjs:111`); Maak huidig en Keten afronden (`ketens/toets.mjs:148`); de net geschreven stand (`ketens/toets.mjs:159`); een nieuwe stap (`ketens/toets.mjs:178`); afvinken met maak huidig (`ketens/toets.mjs:184`); Pak op (`ketens/toets.mjs:206`); todo's na Klaar en beantwoord (`ketens/toets.mjs:251`); wacht en volgende met schaduw (`ketens/toets.mjs:366`); Plan dit (`ketens/toets.mjs:435`) |
| `ketens/toets-db.mjs` | ja (`package.json:18`) | Import uit het archief, de nep-Notion met de flag uit en aan, lezen, afvinken en een nieuwe stap zonder vraag aan Notion, afgevinkte stappen, doorsturen van wat geen keten is, opnieuw importeren, de migratie 1217 heen en terug (`ketens/toets-db.mjs:19-89`) |
| `care/toets.mjs` | ja | De regelronde met `care_moment` (`care/toets.mjs:80`) |
| `orders/toets.mjs` | ja | `order_blokkade` en de ronde met orders (`orders/toets.mjs:99-114`, `orders/toets.mjs:1087`) |
| `licentie/toets.mjs` | ja | `drempelVan` en `licentie_verloopt` (`licentie/toets.mjs:73-74`) |
| `vandaag/toets.mjs` | ja | `regelRijen` (`vandaag/toets.mjs:911`) |
| `kantoor/toets.mjs` | ja | De ketenroutes vanuit het Kantoor, `beantwoordeGesprekken`, `antwoordVanBuiten` (`kantoor/toets.mjs:1147`, `kantoor/toets.mjs:1668`, `kantoor/toets.mjs:1700`) |

De toetsen zijn op koppen gelezen, niet per bewering.

## Wat de toetsen niet dekken, voor zover te zien

- Het scherm Ketens en het vak Plan dit in `app.js`: geen toets gevonden.
- `scripts/ketens.mjs`: geen toets gevonden.
- De route `POST /api/ketens` met `planConcept` (het concept in Gmail): geen eigen blok gevonden; de concepttekst wel (`ketens/toets.mjs:468`).
- De taken in `server.mjs` (`regels`, `keten-beantwoord`, `keten-vanzelf`) zelf: geen toets gevonden in deze bestanden.
- De kop van `regels/toets.mjs:1` noemt drie triggers; het bestand toetst er meer (zie [verschillen](verschillen-documentatie-en-code.md)).

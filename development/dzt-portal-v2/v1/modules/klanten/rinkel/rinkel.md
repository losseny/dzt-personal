# Module: Rinkel (wie belt er)

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De telefooncentrale Rinkel stuurt bij een inkomend gesprek en bij het opnemen een webhook naar het portaal (`rinkel/routes.mjs:1-8`).
Past het nummer van de beller op precies één klant, dan krijgt de collega die opneemt een regel in de inbox: "Belt: <klant>", met de
contactpersoon als die bekend is (`rinkel/routes.mjs:37-38`). Een regel, geen AI (`rinkel/routes.mjs:6`). Het nummer van de beller wordt
niet bewaard (`rinkel/routes.mjs:6`, `migraties/1082-rinkel.sql:3`). De module heeft geen eigen scherm en geen menu-ingang; de regel
verschijnt in de inbox van een andere module. De sleutels voor het webhookadres worden op de server beheerd met een script
(`scripts/rinkel.mjs:1-4`).

## Afbakening en bestanden

Erbij: de webhook `POST /api/rinkel/<sleutel>`, het toetsen van de afzender, het gelijk maken van telefoonnummers, het koppelen aan een
klant, het korte bewaren van een herkend gesprek, de inboxregel bij wie opneemt, het opruimen en het beheer van de sleutels.

Niet erbij (zie [koppelingen](koppelingen.md)): de inbox zelf en het tonen van de regel (module van `inbox/`), de klantdata uit Notion of
PostgreSQL en de klantkaart (module van `klanten/`), de koppeltabel `externe_ref` en `NOTION_BRONNEN` (`koppeling.mjs`), de hash van
een sleutel (`locatie/kern.mjs`).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `rinkel/kern.mjs` | Pure functies: `normaal` (nummer gelijk maken) en `wieBelt` (nummer naar klant) | 32 |
| `rinkel/routes.mjs` | `maakRinkel`: `sleutel` (afzender toetsen) en `ontvang` (een gebeurtenis verwerken); `RINKEL_IPS`, `PAD`, `TEAM` | 50 |
| `rinkel/toets.mjs` | Moduletoets | 74 |
| `scripts/rinkel.mjs` | Sleutel aanmaken, intrekken en de stand lezen; volgens [indeling.md](../../../aanpak/indeling.md) toegewezen aan `uitrol-en-bewaking` (`scripts/`) | 33 |
| `migraties/1082-rinkel.sql` | `rinkel_sleutel`, `rinkel_gesprek`, de soort `beller` in `inbox`, de rechten | 24 |
| `server.mjs` | Import, aanmaken van `rinkel` en de route vóór de identiteit | 2411 (deel) |
| `package.json` | Scripts `rinkel` en `toets:rinkel`; de toets in `toets:keten` | (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:150` (import), `server.mjs:1087` (`maakRinkel({ db, klantData })`),
`server.mjs:1445-1452` (de route). `klantData` is `notionData` uit `maakKlantRoutes` (`server.mjs:597`). Geen achtergrondtaak, geen scherm in
`app.js`, `werk/scherm.js` of `dzt-schil.js`. De route staat niet in [inventaris/routes/](../../../inventaris/routes/routes.md): de server
vergelijkt op het begin van het pad (`server.mjs:1447`).

Gelezen, helemaal: `rinkel/kern.mjs`, `rinkel/routes.mjs`, `rinkel/toets.mjs`, `scripts/rinkel.mjs`, `migraties/1082-rinkel.sql`.
Gelezen, deels: `server.mjs` (150, 597, 1080-1092, 1103-1110, 1380-1458, 226); `migraties/1080-inbox.sql` (1-35); `migraties/1105-inbox-breed.sql` (7);
`klanten/routes.mjs` (35, 60-90); `klanten/kern.mjs` (49, 62); `locatie/kern.mjs` (58); `koppeling.mjs` (18-22); `inbox/inbox.js` (15-19, 126-134);
`portaal/portaal.js` (449); `werk/scherm.js` (de regels met `#klant/`); `package.json` (18, 70-71); `CLAUDE.md` (1985-1998);
`docs/handboek/moduleoverzicht.md` (70).
Niet gelezen: het plan `plannen/portaal-en-modules-30okt.md` waar de code naar verwijst (staat niet in de repo); `klanten/crm-db.mjs` en
`leesNotionBron` (buiten de afbakening).

Onderwerpen die niet gelden: geen achtergrondtaken (er is geen `elke(...)` voor deze module; het opruimen gebeurt bij een inkomend gesprek,
zie RNK-05); geen offline of toestel (de module heeft geen scherm).

## Wie mag wat

De webhook heeft geen gebruiker: hij wordt verwerkt vóór de identiteit (`server.mjs:1445-1447`).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Afzender met een geldige sleutel én een adres uit `RINKEL_IPS` | Een gebeurtenis sturen | `rinkel/routes.mjs:20-27` |
| Databaserol `dzt_uren` (de app) | `rinkel_sleutel` alleen lezen; `rinkel_gesprek` lezen en schrijven | `migraties/1082-rinkel.sql:20-24` |
| Databaserol `dzt_uren_eigenaar` (het script) | Sleutels maken en intrekken | `scripts/rinkel.mjs:1`, `scripts/rinkel.mjs:16`; `rinkel/toets.mjs:39-40` |
| Ontvanger van een regel | Een actief account, rol niet `agent` of `kantoorscherm`, adres op het domein van DZT (namen niet overgenomen) | `rinkel/routes.mjs:15`, `rinkel/routes.mjs:35`; ook `migraties/1080-inbox.sql:28` |

## Functionaliteiten

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| RNK-01 | De webhook ontvangen en de afzender toetsen | aan, geen flag | [rnk-01-webhook-ontvangen-en-afzender-toetsen.md](functionaliteiten/rnk-01-webhook-ontvangen-en-afzender-toetsen.md) |
| RNK-02 | Een telefoonnummer gelijk maken | aan, geen flag | [rnk-02-telefoonnummer-gelijk-maken.md](functionaliteiten/rnk-02-telefoonnummer-gelijk-maken.md) |
| RNK-03 | De beller aan een klant koppelen | aan, geen flag; de bron van de klantdata hangt af van `crm.postgres` | [rnk-03-beller-aan-klant-koppelen.md](functionaliteiten/rnk-03-beller-aan-klant-koppelen.md) |
| RNK-04 | Een inkomend gesprek van een klant bewaren | aan, geen flag | [rnk-04-inkomend-gesprek-bewaren.md](functionaliteiten/rnk-04-inkomend-gesprek-bewaren.md) |
| RNK-05 | Oude gesprekken opruimen | aan, geen flag | [rnk-05-oude-gesprekken-opruimen.md](functionaliteiten/rnk-05-oude-gesprekken-opruimen.md) |
| RNK-06 | Een inboxregel bij wie opneemt | aan, geen flag | [rnk-06-inboxregel-bij-wie-opneemt.md](functionaliteiten/rnk-06-inboxregel-bij-wie-opneemt.md) |
| RNK-07 | Een sleutel aanmaken | aan, alleen op de server met het script | [rnk-07-sleutel-aanmaken.md](functionaliteiten/rnk-07-sleutel-aanmaken.md) |
| RNK-08 | Een sleutel intrekken | aan, alleen op de server met het script | [rnk-08-sleutel-intrekken.md](functionaliteiten/rnk-08-sleutel-intrekken.md) |
| RNK-09 | De stand lezen | aan, alleen op de server met het script | [rnk-09-stand-lezen.md](functionaliteiten/rnk-09-stand-lezen.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen en eenheden | [gegevens.md](gegevens.md) |
| Wat de module altijd afdwingt of nooit doet | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Flags en vaste grenzen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Andere modules, extern, Claude | [koppelingen.md](koppelingen.md) |
| Besluiten en bronnen | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen | [open-vragen.md](open-vragen.md) |

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven toont nog de toewijzing van het moment van schrijven. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/rinkel.mjs` | `uitrol-en-bewaking` | 3 | 1 |

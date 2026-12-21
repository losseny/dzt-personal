# Indeling nagelopen: geen wijziging

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). **Nagelopen door:** Claude, 21 december 2026, op verzoek van Losseny (*"loop de 157 meldingen over de indeling na"*). Overzicht: [indeling-nagelopen.md](indeling-nagelopen.md).

**Soort E, 15 meldingen.** Opmerkingen die geen verplaatsing vragen.

- **Migraties:** een migratie staat in de indeling altijd bij `datamodel`; de module die de tabel gebruikt beschrijft hem in `gegevens.md`. Dat is zo bedoeld.
- **Al verwerkt:** `adresteller.mjs` staat sinds 20 december 2026 bij `platform/server`.
- **"Geen bestand hoort elders":** de schrijver meldt alleen een verband.
- **`docs/`:** de map staat als geheel bij `samenwerking`, die per document zegt bij welke module het hoort.
- **`migraties/1129-shelf.sql`:** door de melder niet beschreven; de migratie staat wel in `platform/datamodel` (migraties 1100 tot en met 1199).

## De meldingen, letterlijk

### Gemeld door `datamodel`

- Geen bestand uit migraties/ hoort elders. Andersom: het mechanisme van de migraties staat in db.mjs (ingedeeld bij server), setup.mjs en uitrol.mjs (uitrol-en-bewaking) en bouwpoort.mjs en toetsdb.mjs (toetsen-en-poorten); beschreven als DAT-01 tot en met DAT-06 op het deel over migraties en genoemd in koppelingen.md, zodat die modules het niet dubbel hoeven uit te werken

### Gemeld door `kansen`

- migraties/1280-offerte-kans-koppelen.sql (de trigger die een offerte aan een kans koppelt) hoort bij offertes. Hier staat hij alleen in koppelingen.md.

### Gemeld door `learning`

- migraties/1015-nieuws-doel.sql (learning.nieuws_gelezen, learning.doel): de tabellen staan in het schema learning, maar alleen team/jedag.mjs gebruikt ze (profiel-en-team). Learning schrijft alleen regels in learning.nieuws

### Gemeld door `prive`

- Geen bronbestand verkeerd ingedeeld. Wel verdeeld: het scherm van Dagelijks leren staat in learning.js en learning/ceo.mjs (module Learning), terwijl de routes in groei/leren.mjs staan (deze module)

### Gemeld door `regels-en-ketens`

- migraties/301-ketens.sql: maakt kantoor_recht, dat alleen door het Kantoor wordt gebruikt; hoort bij kantoor-motor (alleen genoemd in gegevens.md)

### Gemeld door `rinkel`

- migraties/1082-rinkel.sql: hoort bij rinkel (tabellen rinkel_sleutel en rinkel_gesprek); niet als bron in de opdracht opgenomen, wel gelezen en beschreven

### Gemeld door `samenwerking`

- docs/handboek/uitrollen.md en docs/handboek/storingsdraaiboek.md staan bij samenwerking (map docs/), maar gaan inhoudelijk over uitrol-en-bewaking
- De overige documenten in docs/ en de secties van CLAUDE.md horen inhoudelijk bij andere modules; de toewijzing per bestand en per sectie staat in documentatie/docs-overzicht.md en documentatie/claude-md-secties.md

### Gemeld door `schil`

- care/rapport.css en docs/dzt-stijl-norm.md staan als vaste kopie in huisstijl/bron.json maar horen bij care en samenwerking; alleen in koppelingen genoemd

### Gemeld door `server`

- adresteller.mjs staat bij ritten-en-reiskosten, maar telt verzoeken per host en wordt alleen door het opstartblok van de server aangesloten (server.mjs:1770-1773, adresteller.mjs:1-4): hoort bij platform/server of uitrol-en-bewaking

### Gemeld door `uren-mcp`

- Geen bestand uit urenmcp/ hoort elders. Wel: inventaris/routes/urenmcp.md noemt bij urenmcp/mcp.mjs twee routes (regel 581 en 664) die aanroepen zijn van routes van de module projecten (werk/projecten.mjs:838 en :996)
- urenmcp/kenniszoek.mjs staat in deze module maar wordt ook door learning gebruikt (learning/kennis-export.mjs:15, learning/toets.mjs:1061); beschreven hier, genoemd in koppelingen.md

### Gemeld door `vandaag-en-dag`

- vandaag/doorzet.mjs: wordt ook gebruikt door het werkwoord naar in de chat (kantoor-motor); hier beschreven omdat het bestand in vandaag/ staat

### Gemeld door `zoeken-en-inbox`

- migraties/1080, 1105, 1201, 1222, 1224 en 1254 (tabel inbox, inbox_meld en de triggers): vallen onder migraties/ (module datamodel) maar zijn de kern van de inbox; hier beschreven als ZOE-15 tot en met ZOE-20
- migraties/1129-shelf.sql wordt getoetst in eigentodo/toets.mjs maar hoort bij Werk (het project Shelf); niet beschreven

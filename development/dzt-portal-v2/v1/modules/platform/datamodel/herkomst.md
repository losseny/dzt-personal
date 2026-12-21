# Datamodel: herkomst

**Module:** [Datamodel](datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Datums en citaten staan zoals in de bron. Waar de bron geen jaar noemt, staat dat erbij.

| Datum | Wie | Soort | Wat | Bron |
|---|---|---|---|---|
| 12 oktober 2026 | `[onbekend]` | waarneming | Migratie 001 is het vroegere `schema.sql`, ongewijzigd overgenomen; daarna alleen nog nieuwe genummerde bestanden | `migraties/001-basis.sql:1` |
| `[onbekend]` | `[onbekend]` | regel | Een toegepaste migratie nooit wijzigen, een nieuw nummer maken (expand en contract, bouwplan paragraaf 6) | `db.mjs:86-87`; `CLAUDE.md:64` |
| `[onbekend]` | `[onbekend]` | regel | Migreren als eigenaar, draaien als app-rol (bouwplan paragraaf 6, referentie 1) | `server.mjs:1700`; `migraties/007-rechten-runtime-rol.sql:1-3` |
| 13 oktober (jaar niet in de bron) | `[onbekend]` | besluit | Mail krijgt een eigen nummerblok vanaf 101, zodat het niet botst met de reeks van uren, facturen en offertes | `CLAUDE.md:430` |
| 13 oktober 2026 | Dennie | besluit | Meldingen krijgen een eigen nummerblok vanaf 501; Kantoor 201+, ketens 301+, login 401+ | `migraties/501-meldingen.sql:1-2`; `migraties/401-google-login.sql:2` |
| 14 oktober (jaar niet in de bron) | `[onbekend]` | waarneming | Verbindingen blijven open, omdat elke nieuwe verbinding op Windows een nieuw proces is dat wordt gescand | `db.mjs:23-24` |
| 14 oktober (jaar niet in de bron) | `[onbekend]` | waarneming | Een weggevallen verbinding na een herstart van PostgreSQL liet de server omvallen; daarna de foutvanger op de pool | `db.mjs:33-34` |
| 15 oktober (jaar niet in de bron) | `[onbekend]` | waarneming | Een gelijktijdige toetsrun kreeg fout 42501 door de overname; daarna een slot om dat deel van de toets | `toets.mjs:38-40` |
| 21 tot en met 27 oktober 2026 | `[onbekend]` | waarneming | Nummers worden gekozen als "vrij in productie en alle worktrees" | `migraties/901-denktank.sql:1`; `migraties/961-learning.sql:1`; `migraties/991-stagiair-uren.sql:3` |
| 27 oktober 2026 | `[onbekend]` | regel | Vier cijfers mag vanaf 1000; 999 was de laatste van drie cijfers | `db.mjs:44` |
| 15 november (jaar niet in de bron) | Dennie | gezegd | "volgens advies": de pool van de server naar 15 | `server.mjs:1707` |
| 17 november 2026 | Dennie | besluit | "8 ja versie beheer": vanaf 1190 een teruggaand script per migratie | `db.mjs:64`; `migraties/terug/1190-mcp-limieten.sql:1` |
| 15 december 2026 | `[onbekend]` | regel | Het productieslot (S3) om het inrichten en de start | `setup.mjs:16`; `server.mjs:1695` |
| 19 december 2026 | Dennie | gezegd | "Bouw alles volgens advies": de rechten van de rol techlead, die rechtstreeks in de productiedatabase waren gezet, komen in migratie 1560 | `migraties/1560-techlead-rechten.sql:1-4` |
| 20 december 2026 | `[onbekend]` | regel | De bouwpoort (verbeterpunt 46c, d en e): naam, uniek nummer en terugscript | `bouwpoort.mjs:1-4` |
| 20 december 2026 | `[onbekend]` | regel | Het toetssjabloon (verbeterpunt 46a) | `toetsdb.mjs:9-13`; `db.mjs:98-99` |
| 20 december 2026 | `[onbekend]` | waarneming | Autovacuum per tabel strakker (verbeterpunt 36): vijf tabellen hadden nog nooit een autovacuum gehad | `migraties/1650-autovacuum-drukke-tabellen.sql:1-3` |

De herkomst van een groep tabellen staat in het commentaar bovenaan de migratie van die groep; de groepsbestanden noemen de migratie en de regel.

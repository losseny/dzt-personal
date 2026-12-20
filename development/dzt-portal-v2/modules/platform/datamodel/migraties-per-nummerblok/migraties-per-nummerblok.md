# Datamodel: migraties per nummerblok

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Elke migratie uit `migraties/` staat in één van de bestanden hieronder, met wat hij maakt en bij welke groep dat hoort. De indeling is die van honderdtallen; de nummerblokken zoals de bouwers ze afspraken staan bij [DAT-01](../functionaliteiten/mechanisme/dat-01-migratiebestanden-lezen-en-ordenen.md).

| Nummers | Aantal migraties | Regels samen | Met een script in `migraties/terug/` | Bestand |
|---|---|---|---|---|
| 1 tot en met 99 | 29 | 995 | 0 | [migraties-0001-0099.md](migraties-0001-0099.md) |
| 100 tot en met 199 | 35 | 842 | 0 | [migraties-0100-0199.md](migraties-0100-0199.md) |
| 200 tot en met 299 | 8 | 139 | 0 | [migraties-0200-0299.md](migraties-0200-0299.md) |
| 300 tot en met 399 | 4 | 33 | 0 | [migraties-0300-0399.md](migraties-0300-0399.md) |
| 400 tot en met 499 | 1 | 18 | 0 | [migraties-0400-0499.md](migraties-0400-0499.md) |
| 500 tot en met 599 | 15 | 354 | 0 | [migraties-0500-0599.md](migraties-0500-0599.md) |
| 600 tot en met 699 | 11 | 365 | 0 | [migraties-0600-0699.md](migraties-0600-0699.md) |
| 700 tot en met 799 | 1 | 24 | 0 | [migraties-0700-0799.md](migraties-0700-0799.md) |
| 800 tot en met 899 | 1 | 36 | 0 | [migraties-0800-0899.md](migraties-0800-0899.md) |
| 900 tot en met 999 | 20 | 623 | 0 | [migraties-0900-0999.md](migraties-0900-0999.md) |
| 1000 tot en met 1099 | 55 | 1545 | 0 | [migraties-1000-1099.md](migraties-1000-1099.md) |
| 1100 tot en met 1199 | 71 | 1726 | 7 | [migraties-1100-1199.md](migraties-1100-1199.md) |
| 1200 tot en met 1299 | 59 | 1583 | 27 | [migraties-1200-1299.md](migraties-1200-1299.md) |
| 1300 tot en met 1399 | 54 | 1357 | 8 | [migraties-1300-1399.md](migraties-1300-1399.md) |
| 1400 tot en met 1499 | 26 | 576 | 14 | [migraties-1400-1499.md](migraties-1400-1499.md) |
| 1500 tot en met 1599 | 12 | 504 | 4 | [migraties-1500-1599.md](migraties-1500-1599.md) |
| 1600 tot en met 1699 | 5 | 46 | 2 | [migraties-1600-1699.md](migraties-1600-1699.md) |

Samen: 407 migraties, 10766 regels, 62 met een script in `migraties/terug/`.

Migraties zonder groep (51): ze maken of wijzigen geen tabel met `CREATE TABLE` of `ALTER TABLE`, maar zetten bijvoorbeeld een vlag, een recht, een index, een functie of gegevens. Ze staan in de lijsten met een lege kolom Groep.

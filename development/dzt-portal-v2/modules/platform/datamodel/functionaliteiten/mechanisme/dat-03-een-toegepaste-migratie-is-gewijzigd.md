# DAT-03 Een toegepaste migratie die op schijf is gewijzigd, breekt de start af

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Het systeem vergelijkt bij elke ronde de hash van elk al toegepast bestand met de hash die bij het toepassen is bewaard. Verschilt die, dan stopt de ronde met een fout.
- **Stand in v1:** aan (`db.mjs:106-107`).
- **Wie:** geen rol; het geldt voor elke aanroeper van `migreer`.
- **Schermen:** geen scherm. De fout luidt "migratie <naam> is na toepassen gewijzigd; maak een nieuw nummer" (`db.mjs:107`).
- **Routes, functie of taak:** geen route. Onderdeel van `migreer` (`db.mjs:97`, `db.mjs:106-107`).
- **Regels:**
  - De bewaarde hashes komen in één keer uit `schema_migratie` (`db.mjs:97`).
  - De hash is de sha256 van de volledige tekst van het bestand; elke wijziging telt, ook in commentaar (`db.mjs:46-47`).
  - De fout wordt gegooid voordat latere migraties aan de beurt komen; de lus loopt op volgorde van nummer (`db.mjs:105-107`).
  - Bij de start van de server is er geen opvang om de aanroep (`server.mjs:1701-1702`).
  - Een rij in `schema_migratie` waarvan het bestand niet meer op schijf staat wordt niet opgemerkt: de lus loopt over de bestanden, niet over de rijen (`db.mjs:105`).
  - De app-rol kan de bewaarde hash niet wijzigen (`migraties/007-rechten-runtime-rol.sql:15`).
- **Gegevens:** leest `schema_migratie`.
- **Toets:** `toets.mjs:67-69`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de vergelijking van de hash | `db.mjs:107` |
| de hash van een bestand | `db.mjs:47` |
| het besluit in het commentaar (nooit wijzigen, een nieuw nummer) | `db.mjs:86-87` |

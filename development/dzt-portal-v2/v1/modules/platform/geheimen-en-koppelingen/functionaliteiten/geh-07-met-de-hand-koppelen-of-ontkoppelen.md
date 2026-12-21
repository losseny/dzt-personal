# GEH-07 Met de hand koppelen of ontkoppelen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder hangt een klant of project aan een externe pagina of haalt die koppeling weg.
- **Stand in v1:** aan.
- **Wie:** `koppeling.beheer` (`koppeling.mjs:143`).
- **Schermen:** Command, Instellingen › Koppelingen: de keuzelijst en de knop los (`app.js:3040-3043`, `app.js:3048-3050`). De klantkaart van de module klanten stuurt dezelfde aanvraag (`app.js:8903-8905`, `app.js:8940`, `app.js:9082`).
- **Routes, functie of taak:** `POST /api/koppelingen` (`koppeling.mjs:142-157`).
- **Regels:** `intern_type` is `klant` of `project` en `intern_id` is een geldig id, anders 400 (`koppeling.mjs:144`). `extern_id` is `null` of 32 hexadecimale tekens, anders 400 (`koppeling.mjs:145`). De bestaande koppeling van dat interne object gaat altijd eerst weg (`koppeling.mjs:147`). Met een `extern_id` moet die in `externe_bron` staan voor dat type, anders 400 `onbekend in Notion; lees Notion eerst opnieuw` (`koppeling.mjs:149-151`); daarna komt de rij in `externe_ref` met methode `handmatig` (`koppeling.mjs:152-153`). Is de externe pagina al aan een ander gekoppeld, dan botst de primaire sleutel (`migraties/006-koppelingen-en-flags.sql:23`) en geeft de server 409 `bestaat al` (`server.mjs:1648`, `toets.mjs:1503`). Audit `koppeling.gemaakt` of `koppeling.verwijderd` met het externe id (`koppeling.mjs:155`). Of het interne object bestaat wordt niet nagegaan (`koppeling.mjs:144`; de tabel heeft geen verwijzing, `migraties/006-koppelingen-en-flags.sql:19`).
- **Gegevens:** leest `externe_bron`; schrijft `externe_ref`, `audit_event`.
- **Toets:** `toets.mjs:1502-1504`.
- **Zekerheid:** `[gecontroleerd]`. De wijzigende aanvraag draait volgens `server.mjs:6` in één transactie; de mutatielaag zelf (`server.mjs:1151-1169`) is alleen op `BEGIN`, `COMMIT` en `ROLLBACK` bekeken.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/koppelingen'` | `koppeling.mjs:142` |
| `koppel` op het scherm | `app.js:3040` |
| de foutvertaling voor een dubbele sleutel | `server.mjs:1648` |

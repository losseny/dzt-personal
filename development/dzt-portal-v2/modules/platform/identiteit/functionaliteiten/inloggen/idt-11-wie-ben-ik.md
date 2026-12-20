# IDT-11 Wie ben ik

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het scherm vraagt aan de server wie er is aangemeld, met welke rol en welke rechten, en welke onderdelen voor dit account aan staan.
- **Stand in v1:** aan (`server.mjs:654`).
- **Wie:** iedereen met een account. De route staat in de lijsten van de adressen `uren.`, `service.`, `projecten.` en `sales.` (`server.mjs:239`, `server.mjs:250`, `server.mjs:256`) en van de rollen stagiair, partner, marketing en klant (`server.mjs:327`, `server.mjs:341`, `server.mjs:348`, `server.mjs:357`). Hij staat niet in `LEARNING_PAD` (`server.mjs:233`) en niet in `KANTOORSCHERM_ROUTES` (`server.mjs:364`).
- **Schermen:** elke schil vraagt het bij de start; onder meer Command (`app.js:197`), de Uren-app (`urenapp/urenapp.js:64`) en Werk (`werk/scherm.js:102`).
- **Routes, functie of taak:** `GET /api/ik` (`server.mjs:654-680`).
- **Regels:** Het antwoord bevat `id`, `email`, `naam`, `rol`, `sessie` en de gesorteerde lijst `permissies` (`server.mjs:654`). Daarna volgen velden die per onderdeel zeggen of het voor dit account aan staat; die horen bij de modules van die onderdelen (`server.mjs:655-680`, zie [koppelingen](../../koppelingen.md)). Met het tweede slot van de eigenaar dicht geeft de route het beperkte account terug met het adres uit `VERGRENDELD` (`eigenaarslot/slot.mjs:43`, `server.mjs:1539`). Een 403 als JSON op deze route laat de schil de kopieën op het toestel wissen (IDT-12).
- **Gegevens:** leest `feature_flag` en via andere modules hun eigen tabellen; geen schrijven.
- **Toets:** `toets.mjs:229-252`.
- **Zekerheid:** `[gecontroleerd]` voor de basisvelden; de vlagvelden zijn gelezen maar niet per module nagelopen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/ik'` | `server.mjs:654` |

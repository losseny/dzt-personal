# SCH-04 Eén kleurregel voor getallen (`dztKleur`)

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een scherm vraagt met een soort en een waarde een klasse op: goed, let op of rood. De drempels zijn vast en overal gelijk.
- **Stand in v1:** aan; geen flag (`dzt-schil.js:25-35`). `[gecontroleerd]`.
- **Wie:** geen recht; een hulpfunctie voor schermen.
- **Schermen:** geen eigen scherm; gebruikt door schermen van andere modules (zie [koppelingen](../../koppelingen.md)).
- **Routes, functie of taak:** geen route. `window.dztKleur(soort, w)` (`dzt-schil.js:27-32`).
- **Regels:** soorten met vaste grenzen: `stil` 10 en 45, `laat` 1 en 15, `trap` 1 en 2 (`dzt-schil.js:26`); vanaf de tweede grens `bad`, vanaf de eerste `warn`, anders `ok` (`dzt-schil.js:30`). Soort `uren`: 0,9 of meer is `ok`, 0,6 of meer is `warn`, daaronder `bad` (`dzt-schil.js:30`). Een lege of ongeldige waarde of een onbekende soort geeft een lege tekst (`dzt-schil.js:28`, `dzt-schil.js:30`). De stijl van de klassen wordt door het script zelf in de pagina gezet, niet in `dzt-app.css` (`dzt-schil.js:33-34`).
- **Gegevens:** geen.
- **Toets:** `volgende/toets.mjs:11`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GRENS`, `window.dztKleur` | `dzt-schil.js:26`, `dzt-schil.js:27` |

# HOM-02 Home ververst zichzelf stil

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Home tekent zich elke vijf minuten opnieuw zonder naar boven te springen. Dat gebeurt ook nadat de weg-rij is verwerkt.
- **Stand in v1:** aan (`portaal/portaal.js:2818-2825`). `[gecontroleerd]`.
- **Wie:** Iedereen op Home.
- **Schermen:** Home (`/` zonder hash).
- **Routes, functie of taak:** Geen route; `setInterval` van `5 * 60e3` ms en het event `dzt-home-stil` (`portaal/portaal.js:2819`, `portaal/portaal.js:2822-2825`, `portaal/portaal.js:1053`).
- **Regels:** Alleen zonder hash, met een zichtbaar tabblad, met verbinding, zonder open venster en als de focus niet in een invoerveld staat (`portaal/portaal.js:2823-2824`). Een stille verversing die mislukt laat het scherm staan; in de console staat alleen de foutcode (`portaal/portaal.js:2805-2806`). Een stille verversing verzet de focus en de scrollpositie niet (`portaal/portaal.js:2810`).
- **Gegevens:** Leest dezelfde routes als Home (zie HOM-03 tot en met HOM-32).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De klok van vijf minuten | `portaal/portaal.js:2822` |
| `herteken`, het event `dzt-home-stil` | `portaal/portaal.js:1053`, `portaal/portaal.js:2819` |

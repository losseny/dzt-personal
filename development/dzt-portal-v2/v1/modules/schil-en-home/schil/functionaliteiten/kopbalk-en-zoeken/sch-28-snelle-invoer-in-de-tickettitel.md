# SCH-28 Snelle invoer in de tickettitel: `@naam`, `#klant` en een deadline

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat de gebruiker in de titel typt wordt herkend: `@` met een voornaam wordt de collega, `#` met een woord wordt de klant of het project; een datum na voor, tot, uiterlijk of deadline aan het eind wordt de deadline.
- **Stand in v1:** aan; geen flag (`dzt-schil.js:489-513`). `[gecontroleerd]`.
- **Wie:** wie het ticketvenster gebruikt (SCH-27).
- **Schermen:** het titelveld van het ticketvenster (`dzt-schil.js:542-550`).
- **Routes, functie of taak:** geen route. `window.dztLeesTicket(tekst, { team, keuzes }, vandaag)` (`dzt-schil.js:489`).
- **Regels:** `@woord` wordt een collega als precies één voornaam zo begint (`dzt-schil.js:494-495`). `#woord`: eerst een project met precies die code, anders klanten waarvan de naam zonder spaties zo begint, anders projecten met het woord in de naam; alleen bij precies één treffer (`dzt-schil.js:500-503`). Wat niet past blijft in de titel staan en komt in `twijfel` (`dzt-schil.js:496`, `dzt-schil.js:504`). De deadline wordt alleen herkend als alles na het woord een datum is volgens `dztLeesDatum` (`dzt-schil.js:506-509`). De titel begint met een hoofdletter (`dzt-schil.js:512`). Het venster toont onder de titel wat herkend is (`dzt-schil.js:547-548`). Het commentaar noemt een voornaam en een bedrijfsnaam als voorbeeld (`dzt-schil.js:481`, `dzt-schil.js:485`, namen niet overgenomen).
- **Gegevens:** geen.
- **Toets:** `portaal/toets.mjs:555`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `window.dztLeesTicket` | `dzt-schil.js:489` |
| `lees` in het venster | `dzt-schil.js:542` |

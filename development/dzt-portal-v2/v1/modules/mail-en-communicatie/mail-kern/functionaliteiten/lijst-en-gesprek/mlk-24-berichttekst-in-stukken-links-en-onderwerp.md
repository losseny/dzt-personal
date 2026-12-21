# MLK-24 Berichttekst in stukken, links en onderwerp

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de platte tekst van een bericht wordt opgedeeld in eigen tekst, citaat, handtekening, afbeeldingsmerkje, lijn en digestkop. Het scherm toont de eigen tekst open en citaat en handtekening ingeklapt. Alleen https-adressen worden een link; een lijsttag vooraan het onderwerp wordt klein getoond.
- **Stand in v1:** aan (`mailweergave.js:117-147`, `mailweergave.js:154-174`). `[gecontroleerd]`.
- **Wie:** elk scherm dat het script laadt.
- **Schermen:** Command (`app.js:3328-3338`, `app.js:4186-4189`); het losse venster (`mailclient/scherm.js:58-63`, `mailclient/mail.html:6`). Het mailfilter gebruikt de eigen tekst op de server (`mail/filter.mjs:6`, `mail/filter.mjs:24`).
- **Routes, functie of taak:** `mailSegmenten`, `mailLinks`, `mailOnderwerp` op `globalThis` (`mailweergave.js:117`, `mailweergave.js:154`, `mailweergave.js:172`); de server levert het bestand als `/mailweergave.js` (`server.mjs:1188`).
- **Regels:** een citaat begint bij een betrouwbare markering: een `>`-regel, "Op … schreef:", "On … wrote:", een scheidingsregel of een kopblok (`mailweergave.js:7-8`, `mailweergave.js:34-56`). Tussendoor beantwoorde citaten en een lege nieuwe tekst klappen niets in (`mailweergave.js:127-140`). De handtekening begint na een groet, na `-- ` met spatie of bij een disclaimer met twee signalen (`mailweergave.js:9`, `mailweergave.js:23-29`, `mailweergave.js:119`). Een link alleen voor `https://`; langer dan 50 tekens als "domein…" (`mailweergave.js:149-170`). Het script raakt de DOM niet; het scherm maakt elementen met `h()` (`mailweergave.js:11`, `app.js:3332`). Zonder het script valt Command terug op `leesbareMail` (`app.js:3326-3327`).
- **Gegevens:** geen.
- **Toets:** `mail/weergave-toets.mjs` (los en vanuit `mail/toets.mjs:8`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `markering`, `handtekeningStart`, `stukken`, `mailSegmenten`, `mailLinks`, `mailOnderwerp` | `mailweergave.js:34`, `mailweergave.js:70`, `mailweergave.js:96`, `mailweergave.js:117`, `mailweergave.js:154`, `mailweergave.js:172` |
| `mailTekst`, `leesbareMail` | `app.js:3333`, `app.js:3327` |

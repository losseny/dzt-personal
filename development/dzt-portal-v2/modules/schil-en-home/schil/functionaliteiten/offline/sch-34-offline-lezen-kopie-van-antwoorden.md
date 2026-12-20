# SCH-34 Offline lezen: een kopie van antwoorden op het toestel

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een pagina noemt de paden die ze mag bewaren. Een geslaagde `GET` van zo'n pad gaat als kopie op het toestel. Zonder verbinding geeft de gedeelde `api` die kopie terug en staat er een balk Geen verbinding met de tijd van de oudste kopie in beeld.
- **Stand in v1:** achter de flag `portaal.offline` (beginwaarde `false`, `migraties/1194-portaal-offline.sql:6`). `/api/ik` geeft `portaal_offline: true` als die vlag aan staat en de gebruiker de eigenaar is, of `portaal.offline.team` aan staat, of `portaal.offline.account:<id>` aan staat (`server.mjs:664`). `[gecontroleerd]`.
- **Wie:** wie `portaal_offline` krijgt van `/api/ik`; het toestel onthoudt het.
- **Schermen:** de pagina's die `dztOffline.pagina` aanroepen: Home (`portaal/portaal.js`) en Learning (`learning.js`), bevestigd in `portaal/toets.mjs:397`. De balk `#dzt-offline` staat voor `<main>` (`dzt-schil.js:297-306`).
- **Routes, functie of taak:** geen eigen route. `window.dztOffline` (`dzt-schil.js:234-422`): `pagina` (`dzt-schil.js:310`), `heeft` (`dzt-schil.js:311`), `bewaar` (`dzt-schil.js:312-325`), `kopie` (`dzt-schil.js:326-331`), `vers` (`dzt-schil.js:397`), `uitKopie` (`dzt-schil.js:398`), `na` (`dzt-schil.js:400-407`). De aanroepen uit `api` staan in SCH-06.
- **Regels:** de paden van een pagina gelden alleen als op het toestel `dzt.off.aan` waar is (`dzt-schil.js:310`); dat zet `na` na een antwoord van `/api/ik` met een geheel getal als `id` dat niet uit de kopie kwam en met `portaal_offline` waar (`dzt-schil.js:401-405`). Uit elk antwoord gaan de velden weg waarvan de naam past op `VERBODEN`: plek, locatie, adres, e-mail, telefoon, velden op `_cent`, tarief, bedrag, prijs, geld, wachtwoord, login, iban, kvk, btw, `stagiairs` en `extraKeuren` (`dzt-schil.js:237-239`). Eén antwoord boven 400000 tekens wordt niet bewaard (`dzt-schil.js:236`, `dzt-schil.js:316`). Het totaal van alle kopieën is 1500000 tekens; is het vol, dan gaan de oudste weg (`dzt-schil.js:236`, `dzt-schil.js:319-322`). Een kopie telt ten hoogste 14 dagen (`dzt-schil.js:328`). De balk toont de tijd van de oudste kopie die in beeld is gebruikt (`dzt-schil.js:305`, `dzt-schil.js:329`); een nieuw antwoord van de server haalt de balk weg (`dzt-schil.js:397`). Het pad van de kennisbank wordt hier nooit als geheel bewaard (`dzt-schil.js:311`, `dzt-schil.js:314`; zie SCH-36).
- **Gegevens:** geen tabel. Op het toestel in `localStorage`: `dzt.off.k:<pad>` (kopie met tijd), `dzt.off.aan`, `dzt.off.wie` (`dzt-schil.js:235`, `dzt-schil.js:323`, `dzt-schil.js:405`).
- **Toets:** `portaal/toets.mjs:125` (de regels zonder browser, het budget, de paden).
- **Zekerheid:** `[gecontroleerd]`. Welke paden Home en Learning precies noemen is niet gelezen (modules home en learning).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `window.dztOffline` | `dzt-schil.js:234` |
| `VERBODEN`, `schoon` | `dzt-schil.js:237`, `dzt-schil.js:238` |
| `bewaar`, `kopie`, `balk` | `dzt-schil.js:312`, `dzt-schil.js:326`, `dzt-schil.js:297` |
| `portaal_offline` in `/api/ik` | `server.mjs:664` |

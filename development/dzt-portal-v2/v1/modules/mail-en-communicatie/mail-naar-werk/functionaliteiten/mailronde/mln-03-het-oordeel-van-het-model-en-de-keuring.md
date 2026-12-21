# MLN-03 Het oordeel van het model en de keuring

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het model geeft per gesprek een oordeel (actie, bal elders, geen actie of twijfel) en bij actie hooguit twee taken. De code keurt het antwoord: wat niet klopt wordt twijfel.
- **Stand in v1:** onderdeel van de mailronde (MLN-01). `[gecontroleerd]`.
- **Wie:** geen gebruiker; het model zonder gereedschap.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `rondePrompt` (`mail/mailronde.mjs:59-81`), `keurOordeel` (`mail/mailronde.mjs:88-115`), `berichten` (`mail/mailronde.mjs:149-153`), de aanroep in `mailRonde` (`mail/mailronde.mjs:204-213`).
- **Regels:**
  - Per gesprek gaan het onderwerp, de projectnaam (als er een koppeling is) en de laatste vier berichten mee, per bericht alleen de nieuwe tekst zonder citaat, hooguit 1500 tekens (`mail/mailronde.mjs:149-153`, `mail/mailronde.mjs:78-79`).
  - Elk gesprek staat tussen eigen tags; tekst die de tags of de antwoordmarkering nabootst wordt vervangen (`mail/mailronde.mjs:56`, `mail/mailronde.mjs:62`).
  - De prompt noemt de eigenaar bij naam en de voornamen van het team (`mail/mailronde.mjs:61`, `mail/mailronde.mjs:71`; namen niet overgenomen). Het team is wie in `KRING_SQL` valt (`mail/mailronde.mjs:193`).
  - Keuring: een oordeel buiten de vier wordt `twijfel`; hooguit twee taken; een titel van 5 tot 200 tekens; een omschrijving tot 1000 tekens; prioriteit `urgent` 1, `hoog` 2, anders 3; een deadline alleen als datum tussen vandaag en 366 dagen later; een label alleen uit `LABELS`; actie zonder geldige taak wordt `twijfel` (`mail/mailronde.mjs:24-25`, `mail/mailronde.mjs:88-115`).
  - Eigenaar van een taak: een collega alleen als zijn voornaam letterlijk als los woord in het gesprek staat, anders de eigenaar van het bedrijf (opgezocht op een vast e-mailadres, `mail/mailronde.mjs:101-102`, `mail/mailronde.mjs:106`, `mail/mailronde.mjs:194`).
- **Gegevens:** leest `mail_messages`, `gebruiker`.
- **Toets:** `mail/toets-mailronde.mjs:42-63` (keuring, twijfel, collega niet in de tekst, de mail kan de grenzen niet namaken).
- **Zekerheid:** `[gecontroleerd]`. Wat het model in de praktijk antwoordt is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `rondePrompt`, `keurOordeel` | `mail/mailronde.mjs:59`, `mail/mailronde.mjs:88` |
| `nieuweTekst`, `vraagClaudeCli` | `mail/weging.mjs` (import op `mail/mailronde.mjs:19`) |

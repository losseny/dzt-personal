# PRF-29 De moeilijkheid schatten door het model

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een achtergrondtaak laat een taalmodel de moeilijkheid schatten van open tickets die er nog geen hebben. De schatting geldt meteen.
- **Stand in v1:** aan; in de ronde en bij het starten van de taak is geen flag gevonden (`server.mjs:1940-1943`, `seizoen/routes.mjs:86-105`). `[gecontroleerd]`; of de taak in productie loopt is `[onbekend]`.
- **Wie:** geen gebruiker; het systeem.
- **Schermen:** geen scherm; de uitkomst staat in het ticket (PRF-28).
- **Routes, functie of taak:** de taak `seizoen-moeilijkheid` (`server.mjs:1940-1943`), soort `ai` (`achtergrond.mjs:40`); `moeilijkheidRonde` (`seizoen/routes.mjs:86-105`).
- **Regels:** Per ronde de nieuwste 25 werkitems waarvan de soort niet `taak` is, zonder moeilijkheid en met een status buiten `DICHT` (`seizoen/routes.mjs:87-88`). Naar het model gaan het id, de titel en de eerste 600 tekens van de omschrijving, in één vraag (`seizoen/routes.mjs:87`, `seizoen/routes.mjs:90-95`). De server roept `vraagClaudeCli` aan met het model `haiku` en een grens van `120e3` milliseconden (`server.mjs:1941`). Uit het antwoord telt alleen JSON met bekende id's en een van de vier niveaus; de rest blijft leeg en komt een volgende ronde terug (`seizoen/routes.mjs:96-101`). De waarde wordt alleen gezet als het veld nog leeg is, zonder `moeilijkheid_door` (`seizoen/routes.mjs:102`). De taak meldt `ok` als er iets gezet is en anders `niets` (`server.mjs:1942`).
- **Gegevens:** leest en schrijft `werkitem`.
- **Toets:** `seizoen/toets.mjs:104`.
- **Zekerheid:** `[gecontroleerd]`; `vraagClaudeCli` (`mail/weging.mjs`) en `elke` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de taak `seizoen-moeilijkheid` | `server.mjs:1940` |
| `moeilijkheidRonde` | `seizoen/routes.mjs:86` |
| de prompt | `seizoen/routes.mjs:90` |

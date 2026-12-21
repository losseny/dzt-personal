# KPO-32 De login beheren op de opdrachtregel

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script voor de eigenaar op de machine van de server: toegang tot een app geven of intrekken, een nieuwe eenmalige link maken en de apps met wie erbij mag tonen.
- **Stand in v1:** aan; `npm run login` (`package.json:52`).
- **Wie:** wie het script op de machine draait; het script werkt als het eigenaarsaccount, het adres staat hard in de code, namen niet overgenomen (`klantportaal/login-cli.mjs:10`, `klantportaal/login-cli.mjs:14`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `klantportaal/login-cli.mjs` met `toegang`, `link`, `intrekken` en `lijst` (`klantportaal/login-cli.mjs:1-5`, `klantportaal/login-cli.mjs:20-41`).
- **Regels:** alleen een actief account dat niet de agent is (`klantportaal/login-cli.mjs:15`, `klantportaal/login-cli.mjs:23`). Alleen een actieve app (`klantportaal/login-cli.mjs:24`). Toegang geven maakt meteen een link als er nog geen login is (`klantportaal/login-cli.mjs:29-32`). De link gaat via `uitnodigen` zonder kluis (`klantportaal/login-cli.mjs:17`). Er gaat nooit mail uit (`klantportaal/login-cli.mjs:1`).
- **Gegevens:** schrijft `login_app_toegang` en via `uitnodigen` `klant_login` en de rest; leest `login_app`, `gebruiker`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `klantportaal/login-cli.mjs:9` |

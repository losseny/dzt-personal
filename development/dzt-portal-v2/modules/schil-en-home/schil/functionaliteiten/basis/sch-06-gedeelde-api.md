# SCH-06 De gedeelde `api`: verzoeken aan de server met duidelijke fouten

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één functie voor verzoeken aan de server: JSON, een `Idempotency-Key` bij elke wijziging, een tijdgrens en een leesbare fout bij een verlopen aanmelding of geen verbinding. Bij lezen valt hij terug op de offline kopie (SCH-34).
- **Stand in v1:** aan; geen flag (`dzt-schil.js:426-473`). Command, Werk en Uren zetten een eigen `api` eroverheen; de kale blijft bereikbaar als `window.dztApi` (`dzt-schil.js:471-473`). `[gecontroleerd]`.
- **Wie:** geen recht; hulpfunctie. De server beslist per route.
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** geen eigen route. `window.api(pad, { method, body, sleutel, timeout, keepalive })` (`dzt-schil.js:426`).
- **Regels:** een wijziging (alles behalve `GET`) krijgt `content-type` JSON en een `idempotency-key`: de meegegeven sleutel of een nieuwe UUID (`dzt-schil.js:434`). Tijdgrens: de meegegeven waarde, anders 240000 ms voor een wijziging, 8000 ms voor een `GET` met een kopie en 30000 ms voor een `GET` zonder (`dzt-schil.js:435`). Geen antwoord: de kopie, anders een fout met status 0 en een tekst die verschilt voor een tijdgrens en voor geen verbinding (`dzt-schil.js:436-441`). Een omleiding of 401 geeft een fout met status 401 (`dzt-schil.js:442`). Een geslaagde `GET` zonder JSON telt als de aanmeldpagina: de kopie of een fout 401 (`dzt-schil.js:445-449`). Een afgebroken antwoord op een `GET` telt als geen verbinding (`dzt-schil.js:451-459`). Bij 403 of 404 als JSON op een `GET` vergeet de offline laag dat pad; bij 403 op `/api/ik` laadt hij `opslot.js` (`dzt-schil.js:463`). Status 502 tot en met 530 zonder JSON geeft de kopie als die er is (`dzt-schil.js:465`). De fout draagt `status` en de `code` van de server (`dzt-schil.js:466`). Een geslaagde `GET` wordt aan de offline laag aangeboden om te bewaren (`dzt-schil.js:468`).
- **Gegevens:** geen tabel; de kopie staat op het toestel (SCH-34).
- **Toets:** `sales/toets.mjs:63` (de sleutel bij elke wijziging); `portaal/toets.mjs:348` (de terugval op de kopie).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `window.api` | `dzt-schil.js:426` |
| `window.dztApi` | `dzt-schil.js:473` |

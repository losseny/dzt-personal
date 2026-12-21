# ZOE-10 De eigen inbox lezen

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker haalt zijn eigen meldingen op: de nieuwste regels, het aantal ongelezen en het deel daarvan dat chat of een vermelding met @naam is. Bij een melding over een taak of ticket staat ook de status en de deadline van nu.
- **Stand in v1:** aan (`server.mjs:1023`).
- **Wie:** elk aangemeld account behalve de agent (`inbox/routes.mjs:8`). De route ziet alleen de regels van `ik.id` (`inbox/routes.mjs:18`, `inbox/routes.mjs:28`).
- **Schermen:** het belletje en het venster ([ZOE-21](zoe-21-het-belletje-met-teller.md), [ZOE-22](zoe-22-het-venster-inbox.md)); Home leest dezelfde route (`portaal/portaal.js:262`), zie [ZOE-30](zoe-30-haken-voor-home-postvak-en-nieuw-op-je-naam.md).
- **Routes, functie of taak:** `GET /api/inbox` (`inbox/routes.mjs:10`), aangemaakt door `maakInboxRoutes` (`inbox/routes.mjs:7`).
- **Regels:**
  - Alleen regels die niet zijn weggeveegd (`weg IS NULL`) (`inbox/routes.mjs:18`).
  - De regels worden in twee groepen genummerd, nieuwste eerst: de soorten `chat` en `genoemd` samen en alle andere soorten samen. Van elke groep komen hooguit 50 regels mee (`inbox/routes.mjs:15-19`).
  - De volgorde van het antwoord is op `gemaakt` aflopend, dan op `id` aflopend (`inbox/routes.mjs:28`).
  - Uit de sleutel van de regel leidt de route een taak of item af. Begint de sleutel met `projectstap`, `stapwacht` of `stapvrij`, dan is het tweede deel het id van de projecttaak; bij `stapopmerking` zoekt de route de taak op in `projectstap_opmerking`. Begint hij met `werkitem`, `itemwacht` of `triage`, dan is het tweede deel het id van het werkitem; bij `werkbericht` zoekt de route het item op in `werkbericht`. Het tweede deel telt alleen als het uit 1 tot 9 cijfers bestaat (`inbox/routes.mjs:16`, `inbox/routes.mjs:20-24`).
  - `status` en `deadline` komen uit de projecttaak of anders uit het werkitem (`inbox/routes.mjs:26-27`).
  - De tekst van een opmerking komt nooit mee; alleen de titel, wie het deed, de app, het pad en het tijdstip (`inbox/routes.mjs:14`, `inbox/routes.mjs:25`).
  - `ongelezen` telt alle ongelezen regels die niet weg zijn, ook die buiten de lijst van 50 vallen; `gesprek` telt daarvan de soorten `chat` en `genoemd` (`inbox/routes.mjs:29-32`).
  - Sloten van de server: `inbox` staat in de lijsten van Learning (`server.mjs:233`), de Uren-app (`server.mjs:239`), Service en Projecten (`server.mjs:250`), de Sales-schil (`server.mjs:256`) en de stagiair (`server.mjs:328`). Bij de partner staat hij niet (`server.mjs:340-343`).
- **Gegevens:** leest `inbox`, `projectstap`, `projectstap_opmerking`, `werkitem` en `werkbericht`.
- **Toets:** `inbox/toets.mjs` (regels 95-110).
- **Zekerheid:** `[gecontroleerd]`. De sloten in `server.mjs` zijn alleen op de naam `inbox` nagelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakInboxRoutes` | `inbox/routes.mjs:7` |
| `poort` | `inbox/routes.mjs:8` |
| `GET /api/inbox` | `inbox/routes.mjs:10` |
| De lijstquery | `inbox/routes.mjs:16-28` |
| De tellerquery | `inbox/routes.mjs:29-30` |
| Inhaken in de routetabel | `server.mjs:1023` |

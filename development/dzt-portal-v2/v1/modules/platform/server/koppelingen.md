# Server: koppelingen

**Module:** [server](server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

`server.mjs` is het punt waar alle modules samenkomen: het importeert uit bijna elke map (`server.mjs:14-219`). Hieronder staat wat de server van een andere module gebruikt en wat andere modules van de server gebruiken. De namen van de modules volgen `aanpak/indeling.md`.

## Wat de server van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| identiteit | `maakAccessCheck` (`access.mjs`), `maakGoogleLogin` (`google-login.mjs`), `maakEigenaarSlot` (`eigenaarslot/slot.mjs`), `login.html`, `opslot.js` | `server.mjs:15`, `server.mjs:18`, `server.mjs:165`, `server.mjs:1495`, `server.mjs:1326` |
| achtergrond-en-ai | `maakAchtergrond`, `ruimOp`, `legVast` (`achtergrond.mjs`); `laadFilter` (`privacyfilter.mjs`); `laadRoute`, `routeStand` (`ai-route.mjs`); `pushRonde`, `stuurPush`, `stilUur` (`push.mjs`) | `server.mjs:21-24`, `server.mjs:69`, `server.mjs:1742-1750` |
| geheimen-en-koppelingen | `leesGeheim`, `heeftGeheim` (`geheimen.mjs`); `maakKoppelRoutes` (`koppeling.mjs`); `drive.mjs` | `server.mjs:19`, `server.mjs:35`, `server.mjs:214`, `db.mjs:7` |
| uitrol-en-bewaking | `productieslot.mjs` (`eisProductie`), de functies van `backup.mjs`, de voordeur als afzender van de tweede luisteraar | `server.mjs:20`, `server.mjs:1696`, `server.mjs:1796-1805`, `server.mjs:2400-2409` |
| datamodel | de bestanden in `migraties/` die `migreer` toepast | `db.mjs:40-49` |
| uren | `maakUrenRoutes`, `uurInvoer`, `wijzigbaarUur`, `koppelTaak`, `KOPPEL_SQL`, de twee automaten; de vijf urenroutes staan in `server.mjs` (SRV-30) | `server.mjs:36`, `server.mjs:698-743`, `server.mjs:2386-2398` |
| uren-mcp | `maakUrenTools`, `maakUrenMcpHttp`, `maakLimietRoutes` | `server.mjs:149`, `server.mjs:169`, `server.mjs:1276` |
| klanten | `maakKlantRoutes`, `bewaarContact` (in `POST /api/klanten`) | `server.mjs:114-115`, `server.mjs:836` |
| projecten | `geenDubbel` (in `POST /api/projecten`), `bijAkkoord`, `maakProjectRoutes` | `server.mjs:98`, `server.mjs:101`, `server.mjs:880` |
| offertes | `leesSchema` (`termijnen.mjs`, in `PUT /api/klanten/:id`), `maakSalesRoutes` | `server.mjs:25`, `server.mjs:109`, `server.mjs:853` |
| care | `care_contract` in `PUT /api/projecten/:id`, `maakCareRoutes` | `server.mjs:60`, `server.mjs:893` |
| klantportaal | de klantlogin, de webofferte, de offertelink (ingangen voor de identiteit en stromen buiten de router) | `server.mjs:163-168`, `server.mjs:208-209`, `server.mjs:1351-1389`, `server.mjs:1545-1547` |
| mail-kern | `maakMail` en `mail.route` voor alles onder `/api/v1/` | `server.mjs:64`, `server.mjs:466`, `server.mjs:1607-1615` |
| vandaag-en-dag | `maakOpenRoutes` (`openLijst.vergeet()` na elke mutatie), de kern in `open_kern` | `server.mjs:110`, `server.mjs:618-632`, `server.mjs:1637` |
| assistent-en-gesprek | `maakAssistent` (eigen voorvoegsel voor de identiteit), `maakSchermRoutes` (het scherm-kanaal) | `server.mjs:16-17`, `server.mjs:151`, `server.mjs:1316`, `server.mjs:1591` |
| learning | `kennisDoel`, `inLearning`, de beelden in `STATISCH`, `ceoReis` en `ceoRoadmap` (SRV-34) | `server.mjs:84-92`, `server.mjs:1246`, `server.mjs:1330` |
| alle andere modules | hun `maakXRoutes` in de routetabel, hun ronde in een achtergrondtaak, hun pagina in `STATISCH` | `server.mjs:920-1080`, [achtergrondtaken](achtergrondtaken.md), `server.mjs:1187-1246` |
| de privémodules (Fit, Groei, Verbouwing, Financiën, Strategie, HR) | alleen het aansluiten van hun routes en het uitsluiten van hun paden voor de koppeling en de bon; `isFitEigenaar` uit `fit/routes.mjs` is de controle op de eigenaar in heel `server.mjs` | `server.mjs:71`, `server.mjs:392`, `server.mjs:1116`, `server.mjs:1137` |

## Wat andere modules van de server gebruiken

| Wat | Door wie | Vindplaats |
|---|---|---|
| `Fout`, `eis`, `isDatum`, `isId`, `tekst`, `mag`, `audit`, `vlag`, `isEmail`, `isEmails` uit `hulp.mjs` | de routes van bijna alle modules; `server.mjs` exporteert zeven ervan opnieuw | `hulp.mjs:4-38`, `server.mjs:221` |
| `inKring`, `KRING_SQL`, `klantInTekst`, `corrigeerbaar`, `vrijePoort` | zie SRV-38, SRV-40, SRV-41, SRV-42 | `hulp.mjs:13-87` |
| `openDb`, `migreer`, `migraties`, `terugMigratie`, `neemOver` | scripts, toetsen, `setup.mjs`, `uitrol.mjs` | `db.mjs:16-128` |
| `maakServer`, `maakWie` en de hostfuncties (`urenMag`, `portaalMag`, `stagiairMag`, …) | de moduletoetsen | `server.mjs:242-393`, `server.mjs:410`, `server.mjs:459` |
| `csv` | de Uren-app | `server.mjs:446`, `server.mjs:947` |
| `intern(sleutel, ctx)`: een route in het proces aanroepen | Kantoor, takenlijst, kantoorscherm, Uren-app, Werk, troubleshoot, Vraag DZT, sectie, Volgende, beveiliging, dag, scherm, salesapp, de team-MCP | `server.mjs:605`, `server.mjs:638`, `server.mjs:938-947`, `server.mjs:1049-1076`, `server.mjs:1276` |
| `GET /api/health` | `wachter.mjs` en `herstart.mjs` (module uitrol-en-bewaking) | `wachter.mjs:306`, `herstart.mjs:26` |
| `dzt.ik` op de transactie | de triggers van de inbox (module zoeken-en-inbox) | `server.mjs:1152`, `migraties/1080-inbox.sql:20-21` |
| `ctx.geschreven`, `ctx.opPortaal`, `ctx.opSupport`, `ctx.basis`, `ctx.sleutel` | routes van modules die ze lezen (niet per route nagelopen) | `server.mjs:1622-1623` |

## Extern

| Wat | Richting | Vindplaats |
|---|---|---|
| PostgreSQL op `127.0.0.1:5432`, database `dzt_uren` | heen en terug | `db.mjs:26` |
| Cloudflare: de koppen `cf-connecting-ip`, `cf-ray`, `cdn-loop`, `cf-access-jwt-assertion` op een inkomend verzoek | binnen | `server.mjs:367`, `server.mjs:1264` |
| Eén extern adres in de CSP voor thumbnails (`img-src`) | de browser haalt beelden op | `server.mjs:1185` |
| Een eigen verzoek naar `127.0.0.1` voor `POST /api/offerteconcept` (het Kantoor maakt een concept via de eigen route) | de server naar zichzelf | `server.mjs:1809-1813` |

De server zelf roept geen externe dienst aan; dat doen de modules die hij aansluit. De tunnel en Access staan buiten de code van deze module (zie [open vragen](open-vragen.md)).

## Claude (MCP)

De module server heeft geen eigen MCP-tools. De server sluit wel twee wegen aan: de host van de team-MCP (SRV-08) en het agent-account met `AGENT_ROUTES` voor de koppeling op afstand (SRV-12, `server.mjs:368-393`). De tools zelf staan bij de modules uren-mcp en assistent-en-gesprek.

# Identiteit: koppelingen

**Module:** [Identiteit](identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

Wat deze module van een andere gebruikt:

- **server** (`server.mjs`, `hulp.mjs`): de afhandeling van elk verzoek waarin de identiteit, de sloten en de routes van deze module staan; de mutatielaag met transactie voor de routes onder `/api/gebruikers`; `csrf` (`server.mjs:1173`); `STATISCH` voor `/opslot.js` (`server.mjs:1205`); `Fout`, `eis`, `mag`, `audit`, `MODULES`, `rechtenNa` en `modulesVan` uit `hulp.mjs` (`hulp.mjs:4-5`, `hulp.mjs:11`, `hulp.mjs:18`, `hulp.mjs:44-61`). `GET /api/lijsten` levert de lijst accounts voor het scherm Accounts (`server.mjs:533-544`). `GET /api/audit` met het recht `audit.lezen` (`server.mjs:744-750`) is niet als functionaliteit van deze module beschreven.
- **klantportaal** (`klantportaal/login.mjs`, `klantportaal/webauthn.mjs`): het tweede slot gebruikt `keurTotp`, `nieuwGeheim`, `normHerstel`, `b64u`, `vanB64u`, `controleerAanmelding` en `controleerRegistratie` (`eigenaarslot/slot.mjs:24-25`).
- **werk** (`werk/projectdoc.mjs`): de kluis waarmee het geheim van de code-app wordt versleuteld komt uit `maakKluis` (`server.mjs:104`, `server.mjs:479`).
- **geheimen-en-koppelingen** (`geheimen.mjs`): `leesGeheim` voor `google-web`, `mcp-agent` en de sleutel van de kluis (`server.mjs:1739`, `server.mjs:1752`, `server.mjs:479`).
- **achtergrond-en-ai** (`achtergrond.mjs`): `ruimOp` verwijdert verlopen sessies; de taak loopt via het register (`achtergrond.mjs:270-276`, `server.mjs:2208`).
- **prive** (`fit/routes.mjs`): `isFitEigenaar` bepaalt in het tweede slot van het portaal en in `GET /api/ik` of iemand de eigenaar is (`server.mjs:71`, `server.mjs:1550`, `server.mjs:656`).
- **schil** (`dzt-schil.js`, `dzt-app.css`): de inlogpagina en de ontgrendelpagina laden de schil en de stijl (`login.html:8-9`, `eigenaarslot/slot.html:9-10`); `dztOffline.opSlot` laadt `/opslot.js` (`dzt-schil.js:357-360`).
- **uitrol-en-bewaking** (`scripts/eigenaar-slot.mjs`): het commando dat `zetStand` en `herstel` aanroept (`scripts/eigenaar-slot.mjs:8`).

Wat een andere module van deze gebruikt:

- **Elke module** krijgt `ik` (id, e-mail, rol, permissies, `sessie`, `lokaal`, `access`, `agent`) van `gebruiker` (`server.mjs:522-524`) en vraagt rechten met `mag`. Veel modules krijgen het e-mailadres van de eigenaar mee als `eigenaar: EIGENAAR` en vergelijken daar zelf mee (onder meer `server.mjs:592-618`).
- **klantportaal** en **webofferte**: `koekjes` uit `google-login.mjs` (`klantportaal/login.mjs:33`, `webofferte/link.mjs:16`); de tabel `sessie` met een adres (`migraties/1213-klant-login.sql:21-23`); de limiet per IP `binnenLimiet` voor de klantlogin, het akkoord, de offertelink en de upload (`server.mjs:1312`, `server.mjs:1349-1380`); de rol klant met `KLANT_ROUTES` (`server.mjs:357`). De klantlogin zelf (`/auth/klant/`, wachtwoord, code-app, passkey) is van de module klantportaal en is hier niet beschreven.
- **assistent-en-gesprek** (`mcp-http.mjs`, `assistent/`): `maakAccessCheck` (`mcp-http.mjs:22`, `mcp-http.mjs:78`, `server.mjs:1768`); het agent-account en `AGENT_ROUTES` zijn de ingang van de koppeling op afstand (`server.mjs:369-393`).
- **uren-mcp** (`urenmcp/`): de MCP-adressen met hun eigen `aud` en het beperkte account bij het tweede slot (`server.mjs:1294-1301`); de limieten per persoon staan in het venster van een account (`app.js:2956`, `server.mjs:934`).
- **mail**: `ik.access` beslist of Verstuur mag (`mail/verstuur.mjs:65`, `server.mjs:1595`); `/api/v1/` vraagt `mail.gebruiken` (`server.mjs:1608`).
- **harvest-en-overstap**: de eerste rollen kwamen uit Harvest (`migraties/008-rollen-uit-harvest.sql:3-4`, niet verder gelezen).
- **De schillen per adres** (learning, uren, de modules van Werk, kansen, home, klantportaal, marketing-en-content, profiel-en-team): hun paden staan in de lijsten van de sloten per adres en per rol (`server.mjs:233-366`). De inhoud van die lijsten hoort bij die modules; deze module beschrijft alleen het slot.
- **uren**, **schil**, de modules van Werk en Command: hun kopieën op het toestel worden gewist door `opslot.js` (`opslot.js:5-9`).

## Extern

| Dienst | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| Cloudflare Access | Een `GET` naar `/cdn-cgi/access/certs` van het team | De publieke sleutels. De JWT zelf komt mee met elke aanvraag in `Cf-Access-Jwt-Assertion` | `access.mjs:67`, `access.mjs:87-88`, `server.mjs:428-438` |
| Google (OAuth) | De browser gaat naar `accounts.google.com/o/oauth2/v2/auth` met `client_id`, `redirect_uri`, `state`, `nonce`, de PKCE-challenge en `hd`; de server stuurt de code met het clientgeheim naar `oauth2.googleapis.com/token`; een `GET` naar `www.googleapis.com/oauth2/v3/certs` | Een `id_token` met e-mail, `sub`, `hd`, `email_verified` en `nonce`; de publieke sleutels | `google-login.mjs:40`, `google-login.mjs:50-52`, `google-login.mjs:63-65` |
| De code-app van de eigenaar | Een `otpauth`-URI met het geheim, als QR-code (SVG) en als tekst op het scherm | Codes van zes cijfers die de eigenaar intikt | `eigenaarslot/slot.mjs:132-133` |
| De browser (WebAuthn) | Opties voor het maken en gebruiken van een passkey | De registratie of de handtekening | `eigenaarslot/slot.mjs:158-160`, `eigenaarslot/slot.mjs:182`, `eigenaarslot/slot.js:53`, `eigenaarslot/slot.js:95` |

De QR-code wordt op de eigen server gemaakt met het pakket `uqr` (`eigenaarslot/slot.mjs:21`, `package.json:197`).

## Claude (MCP)

Deze module heeft geen eigen MCP-tools. Het agent-account (IDT-04) is de identiteit waarmee de koppeling op afstand binnenkomt; de tools zelf horen bij de module assistent-en-gesprek. Op de MCP-adressen van het team komt iemand binnen met zijn eigen Access-identiteit (`server.mjs:1294-1301`); die tools horen bij de module uren-mcp.

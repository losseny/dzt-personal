# Externe adressen

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Patroon: `https://<host>` in een `.mjs`-bestand dat geen toets is en niet in `scripts/` staat. Een adres in de code is nog geen koppeling: het kan ook een link in een tekst of een toegestane bron in de CSP zijn. Per koppeling uitzoeken wat er heen en terug gaat hoort bij de doorsnede over koppelingen.

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Aantal hosts: **46**.

| Host | Modules | Bestanden |
|---|---|---|
| `www.googleapis.com` | (root), amex, docmap, documenten, inkooporder, mail, voortgang | `agenda.mjs`, `amex/amex.mjs`, `docmap/docmap.mjs`, `documenten/routes.mjs`, `drive.mjs`, `google-login.mjs`, `inkooporder/inkooporder.mjs`, `mail/gmail/client.mjs`, `sleutel-drive-amex.mjs`, `sleutel-drive-docmap.mjs`, `sleutel-drive-lezen.mjs`, `voortgang/routes.mjs` |
| `app.dztechnologies.dev` | (root), klantportaal, mail, urenmcp, werk, wispr | `agenda.mjs`, `klantportaal/login.mjs`, `mail/planblok.mjs`, `mail/werklijst.mjs`, `notion-notities.mjs`, `notitie-ai.mjs`, `notitie-dossier.mjs`, `uren.mjs`, `urenmcp/mcp.mjs`, `werk/projecten.mjs`, `wispr/lezer.mjs` |
| `portal.dztechnologies.dev` | (root), declaraties, fit, learning, licentie, regels, teambord, urenmcp, vandaag | `declaraties/bundel.mjs`, `fit/coachkern.mjs`, `learning/link.mjs`, `licentie/licentie.mjs`, `push.mjs`, `regels/kern.mjs`, `teambord/routes.mjs`, `uren.mjs`, `urenmcp/mcp.mjs`, `vandaag/open.mjs`, `wachter.mjs` |
| `api.notion.com` | (root), ketens, learning, mail, notion-archief | `ketens/ketens-db.mjs`, `ketens/mailsync.mjs`, `ketens/schrijf.mjs`, `koppeling.mjs`, `learning/kennis.mjs`, `mail/notion-todo.mjs`, `notion-archief/archiveer.mjs`, `notion-notities.mjs`, `sleutel-notion-schrijven.mjs` |
| `mijn.dztechnologies.dev` | (root), beveiliging, care, huisstijl, klantportaal, webofferte | `beveiliging/melding.mjs`, `care/onboardingmail.mjs`, `huisstijl/mail.mjs`, `klantportaal/klantmail.mjs`, `klantportaal/login-cli.mjs`, `klantportaal/routes.mjs`, `wachter.mjs`, `webofferte/link.mjs`, `webofferte/webofferte.mjs` |
| `service.dztechnologies.dev` | beveiliging, kantoor, seizoen, vandaag, werk, zoek | `beveiliging/bot.mjs`, `beveiliging/melding.mjs`, `kantoor/linear.mjs`, `seizoen/push.mjs`, `vandaag/doorzet.mjs`, `werk/escalatie.mjs`, `werk/lezers.mjs`, `werk/push.mjs`, `zoek/zoek.mjs` |
| `api.linear.app` | dag, kantoor, klanten, mail, triage, werk | `dag/routes.mjs`, `kantoor/bronnen.mjs`, `kantoor/linear.mjs`, `klanten/inkoop.mjs`, `mail/werk.mjs`, `triage/ronde.mjs`, `werk/spiegel.mjs` |
| `www.dztechnologies.nl` | (root), care, huisstijl, klantportaal, mail | `care/onboardingmail.mjs`, `gmail.mjs`, `handtekening.mjs`, `huisstijl/mail.mjs`, `klantportaal/klantmail.mjs`, `mail/concepten.mjs` |
| `gmail.googleapis.com` | (root), mail | `agenda.mjs`, `gmail.mjs`, `mail/gmail/client.mjs`, `mail/verstuur.mjs`, `mail/verwijder.mjs` |
| `mail.google.com` | (root), dag, mail | `dag/reis.mjs`, `facturen.mjs`, `mail/mailronde.mjs`, `mail/notion-todo.mjs`, `sales.mjs` |
| `accounts.google.com` | (root), mail | `agenda.mjs`, `drive.mjs`, `google-login.mjs`, `mail/gmail/index.mjs` |
| `oauth2.googleapis.com` | (root), mail | `agenda.mjs`, `drive.mjs`, `google-login.mjs`, `mail/gmail/client.mjs` |
| `projecten.dztechnologies.dev` | klanten, vandaag, werk, zoek | `klanten/inkoop.mjs`, `vandaag/overzicht.mjs`, `werk/projecten.mjs`, `zoek/zoek.mjs` |
| `www.notion.so` | mail, offboarding, salesdb, werk | `mail/werk.mjs`, `offboarding/kern.mjs`, `salesdb/kansen.mjs`, `werk/projecten.mjs` |
| `drive.google.com` | idee, inkooporder, mail | `idee/kern.mjs`, `inkooporder/inkooporder.mjs`, `mail/projectbijlage.mjs` |
| `dztechnologies.nl` | (root), dag, mail | `dag/routes.mjs`, `mail/concepten.mjs`, `producten.mjs` |
| `i.ytimg.com` | (root), learning | `learning/routes.mjs`, `learning/stof.mjs`, `server.mjs` |
| `linear.app` | learning, offboarding, werk | `learning/dagplan.mjs`, `offboarding/kern.mjs`, `werk/routes.mjs` |
| `www.linkedin.com` | (root), kantoor, mail | `handtekening.mjs`, `kantoor/leads.mjs`, `mail/concepten.mjs` |
| `api.harvestapp.com` | (root) | `harvest.mjs`, `sleutel-harvest.mjs` |
| `api.openai.com` | (root), content | `content/media.mjs`, `sleutel-openai.mjs` |
| `github.com` | urenmcp, werk | `urenmcp/mcp.mjs`, `werk/routes.mjs` |
| `teams.microsoft.com` | vandaag, werk | `vandaag/moment.mjs`, `werk/projectauto.mjs` |
| `www.instagram.com` | (root), mail | `handtekening.mjs`, `mail/concepten.mjs` |
| `www.youtube.com` | learning | `learning/routes.mjs`, `learning/stof.mjs` |
| `api.cloudflare.com` | webaanvraag | `webaanvraag/aanvraag.mjs` |
| `api.met.no` | dag | `dag/routes.mjs` |
| `api.msrc.microsoft.com` | beveiliging | `beveiliging/bronnen.mjs` |
| `api.wisprflow.ai` | wispr | `wispr/lezer.mjs` |
| `calendar.google.com` | mail | `mail/werklijst.mjs` |
| `doc.developer.milestonesys.com` | learning | `learning/route.mjs` |
| `doc.milestonesys.com` | learning | `learning/route.mjs` |
| `id.getharvest.com` | (root) | `sleutel-harvest.mjs` |
| `meet.google.com` | werk | `werk/projectauto.mjs` |
| `msrc.microsoft.com` | beveiliging | `beveiliging/bronnen.mjs` |
| `nominatim.openstreetmap.org` | dag | `dag/routes.mjs` |
| `platform.openai.com` | (root) | `sleutel-openai.mjs` |
| `portal-mcp.dztechnologies.dev` | urenmcp | `urenmcp/mcp.mjs` |
| `raw.githubusercontent.com` | beveiliging | `beveiliging/bronnen.mjs` |
| `routes.googleapis.com` | (root) | `vertrekadres.mjs` |
| `tile.openstreetmap.org` | dag | `dag/routes.mjs` |
| `uren.dztechnologies.dev` | (root) | `agenda.mjs` |
| `www.cisa.gov` | beveiliging | `beveiliging/bronnen.mjs` |
| `www.cve.org` | beveiliging | `beveiliging/bronnen.mjs` |
| `www.google.com` | dag | `dag/kern.mjs` |
| `www.milestonesys.com` | learning | `learning/route.mjs` |

# MLK-05 Gmail verbinden (OAuth met bundels)

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de editor van een mailbox verbindt die mailbox met Gmail via Google OAuth (PKCE). Er zijn drie bundels toestemmingen: `lezen` (alleen readonly), `archief` (readonly plus modify) en `support` (readonly plus compose). Na terugkeer bewaart de server het refresh-token versleuteld en zet hij de sync op een volledige eerste import.
- **Stand in v1:** achter de flag `mail.gmail` (false, `migraties/105-mail-v1.sql:52`); zonder vlag geeft `startOAuth` `gmail_disabled` (`mail/gmail/index.mjs:34`). Het scherm biedt de knop alleen op de server zelf aan (`127.0.0.1:8096` of `localhost:8096`, `app.js:4368`, `app.js:4385-4386`). `[gecontroleerd]`.
- **Wie:** alleen een `editor` van de mailbox; is er al een verbinding, dan alleen wie die maakte (`mail/gmail/index.mjs:18-26`).
- **Schermen:** Command `#mail/instellingen`: Verbind Gmail, Opnieuw verbinden, Toestemming geven voor archiveren (`app.js:4385`, `app.js:4394-4396`); terugkeer naar `/#mail/instellingen/<uitkomst>` met de tekst uit `MAILUITKOMST` (`app.js:3322`, `app.js:4376`).
- **Routes, functie of taak:** `POST /api/v1/mailboxes/:id/oauth/start` (`mail/routes.mjs:596-605`); `GET /api/v1/gmail/oauth/callback` (`mail/routes.mjs:606-620`); `startOAuth`, `finishOAuth` (`mail/gmail/index.mjs:41-99`); `exchange`, `profile` (`mail/gmail/client.mjs:87-95`); `BUNDELS` (`mail/gmail/client.mjs:7`).
- **Regels:** de bundel van een supportmailbox is altijd `support`; anders `archief` als de body dat vraagt, anders `lezen` (`mail/routes.mjs:600-601`). De sessie wordt gebonden met een cookie `dzt_mail_oauth`, HttpOnly, SameSite Lax, pad `/api/v1/gmail`, 600 seconden, Secure behalve op 127.0.0.1 of localhost (`mail/routes.mjs:597`, `mail/routes.mjs:602-604`). De state is 10 minuten geldig en alleen de laatst gestarte flow per mailbox telt (`mail/gmail/index.mjs:52-55`). De verifier wordt versleuteld bewaard (`mail/gmail/index.mjs:56`). `login_hint` is het adres van de mailbox; `prompt=consent` (`mail/gmail/index.mjs:60-62`). De state wordt verbruikt voor Google wordt gevraagd (`mail/gmail/index.mjs:70-77`). De verleende scopes moeten exact de bundel zijn (`mail/gmail/index.mjs:11-16`, `mail/gmail/index.mjs:79`). Het Gmail-profiel moet hetzelfde adres hebben, anders `gmail_account_mismatch` (`mail/gmail/index.mjs:81`). Bij een gewijzigde generatie van de verbinding 409 (`mail/gmail/index.mjs:86`). Audit `gmail.connected` (`mail/gmail/index.mjs:96`). De callback gaat altijd met 303 naar een vaste plek zonder code of state in de adresbalk, met `referrer-policy: no-referrer` en wist de cookie (`mail/routes.mjs:608-609`); uitkomsten `geannuleerd`, `verbonden`, `ander-account`, `mislukt` (`mail/routes.mjs:610-618`). Na verbinden is de volgende poging meteen (`mail/routes.mjs:614`). De redirect is vast `http://127.0.0.1:8096/api/v1/gmail/oauth/callback` (`mail/gmail-dienst.mjs:25`); `enabled` weigert een redirect die niet https is, behalve loopback (`mail/gmail/index.mjs:36-38`). De OAuth-client is die van Drive (`mail/gmail-dienst.mjs:31-32`).
- **Gegevens:** schrijft `gmail_oauth_states`, `gmail_connections`, `gmail_sync_state`, `audit_events`; leest `mailboxes`, `mailbox_grants`.
- **Toets:** `mail/toets.mjs:155` (fase 2: verbinden); `mail/toets.mjs:1807` (archiveren in Gmail, eigen toestemming).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /mailboxes/:id/oauth/start'`, `'GET /gmail/oauth/callback'` | `mail/routes.mjs:596`, `mail/routes.mjs:606` |
| `startOAuth`, `finishOAuth`, `scope`, `canConnect` | `mail/gmail/index.mjs:41`, `mail/gmail/index.mjs:65`, `mail/gmail/index.mjs:11`, `mail/gmail/index.mjs:18` |
| `BUNDELS`, `REDIRECT`, `maakGmail` (dienst) | `mail/gmail/client.mjs:7`, `mail/gmail-dienst.mjs:25`, `mail/gmail-dienst.mjs:28` |

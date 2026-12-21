# MLK-44 Push: toestellen aanmelden

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker meldt een toestel aan voor pushmeldingen ("Gevraagd aan jou" en de bundels), ziet zijn toestellen met de laatste melding en verwijdert er een. Het versturen van meldingen hoort bij een andere module.
- **Stand in v1:** aan voor aanmelden (`mail/routes.mjs:636-651`); de vlag `cc.push.vraag` (false, `migraties/117-push-vraag.sql:24`) wordt alleen teruggegeven als `enabled` (`mail/routes.mjs:636`). Zonder VAPID-sleutels geen knop (`app.js:4308`). `[gecontroleerd]`.
- **Wie:** alleen voor zichzelf; de ontvanger is nooit invoer (`mail/routes.mjs:635`).
- **Schermen:** Command `#mail/instellingen`, Meldingen op dit toestel, alleen bij een eigen gewone mailbox (`app.js:4285-4317`, `app.js:4398`).
- **Routes, functie of taak:** `GET /api/v1/push` (`mail/routes.mjs:636-637`); `POST /api/v1/push` (`mail/routes.mjs:638-646`); `DELETE /api/v1/push/:id` (`mail/routes.mjs:647-651`); `keurInschrijving` uit `push.mjs` (`mail/routes.mjs:35`, `mail/routes.mjs:639`).
- **Regels:** een ongeldige inschrijving geeft 400 (`mail/routes.mjs:640`). Hetzelfde endpoint van een ander geeft 409 (`mail/routes.mjs:642-644`); van dezelfde actor worden sleutels en naam bijgewerkt en `verlopen` gewist (`mail/routes.mjs:642-643`). Verwijderen alleen eigen toestellen (`mail/routes.mjs:648`). Het scherm vraagt toestemming in de klik zelf en noemt het toestel iPhone, iPad, Android of Computer (`app.js:4291-4299`).
- **Gegevens:** schrijft en leest `push_toestel`.
- **Toets:** `mail/toets.mjs:1032` (push "Gevraagd aan jou").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De pushroutes, `pushVak` | `mail/routes.mjs:636`, `app.js:4285` |

# KTH-02 Een oude klantaanvraag met de hand koppelen

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker plakt het Gmail-thread-id of de link van de mail van de klant bij een offerte in concept. Die mail wordt de klantaanvraag van het dossier en de streefdatum wordt vijf werkdagen na de eerste mail van de klant.
- **Stand in v1:** aan; geen flag (`kantoor/dossier.mjs:221-239`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`kantoor/dossier.mjs:222`). Het gesprek moet in een postvak staan waar de gebruiker editor is (`kantoor/dossier.mjs:211-213`). Op het portaal alleen de eigenaar (`server.mjs:294`).
- **Schermen:** Sales, detail van een offerte in concept, onder "Een oude aanvraag koppelen" de knop Koppel klantaanvraag; alleen zolang er nog geen aanvraag is (`sales/schermen.js:2213-2219`, `sales/schermen.js:2231-2234`).
- **Routes, functie of taak:** `POST /api/offertes/:id/dossier` met `{ klantThread }` (`kantoor/dossier.mjs:221`, `kantoor/dossier.mjs:231-239`).
- **Regels:** de offerte wordt vergrendeld (`FOR UPDATE`, `kantoor/dossier.mjs:223`); onbekend 404 (`kantoor/dossier.mjs:224`). Een geïmporteerde offerte wordt geen dossier: 409 (`kantoor/dossier.mjs:225`). Alleen een offerte in concept: 409 (`kantoor/dossier.mjs:226`). Het id zijn de laatste zestien hex-tekens uit de invoer (`gmailId`, `kantoor/dossier.mjs:207`); niets gevonden 400 (`kantoor/dossier.mjs:228`). Het gesprek staat niet in DZT Mail of niet in het eigen postvak: 404 (`kantoor/dossier.mjs:230`). Al een klantaanvraag: 409 (`kantoor/dossier.mjs:232`). De aanvraag hoort al bij een ander dossier: 409 (`kantoor/dossier.mjs:233`), ook bewaakt door een unieke index (`migraties/510-offertedossier.sql:10`). Geen inkomende mail in het gesprek: 400 (`kantoor/dossier.mjs:234-235`). De streefdatum is `plusWerkdagen` van de dag van de eerste inkomende mail met `STREEF_NA` = 5 (`kantoor/dossier.mjs:236`, `kantoor/dossier.mjs:33`). Audit `offerte.dossier_aanvraag` (`kantoor/dossier.mjs:237`).
- **Gegevens:** leest `offerte`, `mail_threads`, `app_users`, `mailbox_grants`, `mail_messages`; schrijft `offerte.aanvraag_thread` en `offerte.streef_op`.
- **Toets:** `kantoor/toets-dossier.mjs:158-174`; de weigering bij een import in `toets-offerteimport.mjs:169`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/dossier'`, `thread`, `gmailId` | `kantoor/dossier.mjs:221`, `kantoor/dossier.mjs:211`, `kantoor/dossier.mjs:207` |
| `plusWerkdagen`, `STREEF_NA` | `kantoor/dossier.mjs:28`, `kantoor/dossier.mjs:33` |
| `koppel` in `dossierKaart` | `sales/schermen.js:2213` |

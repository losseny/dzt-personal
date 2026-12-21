# MLN-14 Ja of Nee op een projectvoorstel

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zegt Ja (eventueel met aangepaste tekst) of Nee op een voorstel. Ja schrijft één regel in het projectlog, alleen voor hem.
- **Stand in v1:** aan (`mail/projectvoorstel.mjs:74-88`, `mail/routes.mjs:706-711`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`mail/routes.mjs:707`) en alleen op zijn eigen voorstel (`mail/projectvoorstel.mjs:76`).
- **Schermen:** het losse mailvenster, de voorstelkaart met Ja, in het log en Nee (`mailclient/scherm.js:134-143`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/projectvoorstel/beslis` met `id`, `ja` en eventueel `tekst` (`mail/routes.mjs:706-711`); `beslisVoorstel` (`mail/projectvoorstel.mjs:74-88`).
- **Regels:**
  - `id` een uuid en `ja` een boolean, anders 400 (`mail/routes.mjs:708`). In een transactie, met het voorstel vergrendeld (`mail/routes.mjs:709`, `mail/projectvoorstel.mjs:75-76`).
  - Al beslist: de bestaande stand terug, geen tweede regel (`mail/projectvoorstel.mjs:78`).
  - Nee: stand `nee` (`mail/projectvoorstel.mjs:79`).
  - Ja: hangt het gesprek inmiddels aan een ander project, dan 409 (`mail/projectvoorstel.mjs:80`). De tekst 1 tot 2000 tekens, anders 400 (`mail/projectvoorstel.mjs:81-82`). De regel krijgt de soort uit het voorstel, bron `mailvoorstel`, `extern_id` het voorstel-id, de datum van vandaag in Amsterdam en `alleen_eigenaar = true` (`mail/projectvoorstel.mjs:83-85`).
- **Gegevens:** schrijft `project_log`, `mail_projectvoorstel`; leest `mail_threads`, `mail_thread_projects`.
- **Toets:** `mail/toets.mjs:3699-3703`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `beslisVoorstel` | `mail/projectvoorstel.mjs:74` |
| `voorstelKaart` | `mailclient/scherm.js:135` |

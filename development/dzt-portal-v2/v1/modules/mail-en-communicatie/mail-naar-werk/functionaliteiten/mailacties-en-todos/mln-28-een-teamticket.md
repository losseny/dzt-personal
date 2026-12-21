# MLN-28 Een teamticket uit de mail

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een teamklus uit de mail wordt een ticket voor een vaste collega, met een tweede collega in de tekst en de link naar het gesprek. Met de flag `werk.schrijver` aan in DZT Service, anders in Linear.
- **Stand in v1:** achter het beleid van de actie (MLN-25). De weg hangt af van `werk.schrijver` (`mail/notion-todo.mjs:274`, `werk/spiegel.mjs:22`), beginwaarde false (`migraties/1091-werk-schrijver.sql:6`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde.
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** de takken `ticket` in `voerActiesUit` (`mail/notion-todo.mjs:274-306`).
- **Regels:**
  - DZT Service: het ticket op naam van een vaste collega, opgezocht op een vast e-mailadres (`COLLEGAS` uit `kantoor/linear.mjs`; namen niet overgenomen); geen account: `mislukt` (`mail/notion-todo.mjs:278-279`). Bron `teamticket` met het actie-id als `bronRef`: opnieuw proberen geeft hetzelfde ticket (`mail/notion-todo.mjs:276-277`, `mail/notion-todo.mjs:283`). De tekst noemt twee collega's bij naam (`mail/notion-todo.mjs:283`; namen niet overgenomen).
  - Linear: zonder sleutel `mislukt`; al gevraagd: `onbekend`; team `Service` via `maakIssue` met de markering; een duidelijk nee is `mislukt`, anders `onbekend` en nooit opnieuw (`mail/notion-todo.mjs:291-305`).
  - De link naar het gesprek alleen bij een gespreks-id in Gmail-vorm (`mail/notion-todo.mjs:282`, `mail/notion-todo.mjs:298`).
- **Gegevens:** schrijft `mail_actie`, `werkitem` (via `maakTicket` uit `werk/routes.mjs`); leest `gebruiker`, `feature_flag`.
- **Toets:** `mail/toets.mjs:1328-1371`.
- **Zekerheid:** `[gecontroleerd]`. `maakTicket` en `maakIssue` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Takken `ticket` | `mail/notion-todo.mjs:274`, `mail/notion-todo.mjs:290` |

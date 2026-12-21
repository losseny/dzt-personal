# PUI-22 Mailvoorstel na tekenen of afronden

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na tekenen of afronden staat er één mailvoorstel in Command aan een contactpersoon van de klant, met het opleverrapport als bijlage.
- **Stand in v1:** aan bij elke vastlegging; er wordt niets verstuurd (commentaar `oplevering/oplevering.mjs:16-19`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de mailbox van de eigenaar (`oplevering/oplevering.mjs:278-279`).
- **Schermen:** geen scherm in deze module; het voorstel staat in Command (module Mail).
- **Routes, functie of taak:** `mailVoorstel` (`oplevering/oplevering.mjs:273-294`), `ontvangerVoor` (`oplevering/oplevering.mjs:193-197`), `opleverMail` (`oplevering/oplevering.mjs:199-205`), aangeroepen uit `vastleggen` (`oplevering/oplevering.mjs:265`).
- **Regels:**
  - De ontvanger komt alleen uit de contactpersonen van de klant of zijn integrator: wie tekende als die naam er precies één keer staat, anders de enige contactpersoon, anders geen voorstel (`oplevering/oplevering.mjs:192-197`, `oplevering/oplevering.mjs:276-277`).
  - Zonder mailbox van de eigenaar: code `geen_mailbox` (`oplevering/oplevering.mjs:280`).
  - Sleutel `opleverrapport-<project>-<document>`; de tekst alleen bij revisie 1; `bron = 'ai'`, `voorstel = 'oplevering'` (`oplevering/oplevering.mjs:281-288`).
  - De tekst is vast, in het Nederlands, met het aantal restpunten (`oplevering/oplevering.mjs:199-205`).
  - Alles via `db` buiten de transactie: een fout draait de oplevering niet terug en geeft code `fout` (`oplevering/oplevering.mjs:269-272`, `oplevering/oplevering.mjs:290-293`).
  - Audit `oplevering.mailvoorstel` met voorstel en code (`oplevering/oplevering.mjs:266`); de code staat in het antwoord als `mail` (`oplevering/oplevering.mjs:267`).
- **Gegevens:** schrijft `mail_drafts`; leest `klant`, `klant_contact`, `gebruiker`, `app_users`, `mailbox_grants`, `mailboxes`.
- **Toets:** `oplevering/toets.mjs:192`.
- **Zekerheid:** `[gecontroleerd]`; `mail/concepten.mjs` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mailVoorstel`, `ontvangerVoor`, `opleverMail` | `oplevering/oplevering.mjs:273`, `oplevering/oplevering.mjs:193`, `oplevering/oplevering.mjs:199` |
| `contactenVan`, `mailboxVan` (uit Voortgang) | `voortgang/routes.mjs:57`, `voortgang/routes.mjs:108` |

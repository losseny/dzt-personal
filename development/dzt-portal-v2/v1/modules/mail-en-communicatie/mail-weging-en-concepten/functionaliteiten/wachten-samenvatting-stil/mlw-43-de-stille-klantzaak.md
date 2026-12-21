# MLW-43 De stille klantzaak

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** ligt een vraag van een klant vijf werkdagen of langer onbeantwoord, ook als hij bij een collega ligt, dan krijgt het gesprek een werkitem Opvolgen en een markering in de werklijst. De code heeft ook een push naar de eigenaar.
- **Stand in v1:** het werkitem: aan, geen flag (`mail/stil.mjs:161-166`). De push: achter de flag `cc.push.stil` (beginwaarde true, `migraties/130-mail-stil.sql:5-7`; `mail/stil.mjs:174`), maar de taak geeft geen VAPID-sleutels mee, dus er gaat geen push uit (`server.mjs:2044`, `mail/stil.mjs:171`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; per gesprek de eerste editor van de mailbox (`mail/stil.mjs:84`). De push alleen naar de eigenaar (`mail/stil.mjs:179-180`).
- **Schermen:** de werklijst en Vandaag (via `stilleZaken`, `mail/werklijst.mjs:25`; modules mail-kern en home).
- **Routes, functie of taak:** de taak `mail-stil` elke 30 minuten, soort `regel` (`server.mjs:2041-2047`, `achtergrond.mjs:42`); `stilRonde` (`mail/stil.mjs:157-198`), `stilleZaken` (`mail/stil.mjs:111-140`), `stilVan` (`mail/stil.mjs:53-70`), `werkdagenTussen` (`mail/stil.mjs:31-38`), `stilTekst` (`mail/stil.mjs:145-152`), `isKlantAdres` (`mail/stil.mjs:45`).
- **Regels:**
  - Kandidaat: het laatste bericht van een externe, niet-automatische afzender is 4 tot 60 dagen oud, het gesprek staat nog in de werk-Inbox, niet privé, niet op Klaar, niet door de mens op info of spam gezet, geen werkitem op niet nodig of akkoord na dat bericht, geen leveranciersfactuur, geen antwoord van een leverancier op een eigen vraag en niemand van ons schreef de klant daarna aan, ook niet in een ander gesprek (`mail/stil.mjs:73-108`).
  - Beantwoord in het gesprek zelf door de eigenaar of een collega met de klant in Aan of Cc: niet stil (`mail/stil.mjs:58-60`). Stil sinds het klantbericht of het latere interne bericht (doorgestuurd of een collega schreef) (`mail/stil.mjs:61-68`).
  - Werkdagen: maandag tot vrijdag zonder Nederlandse feestdagen (`feestdag` uit `mail/planblok.mjs`); stil vanaf `STIL_NA` (5) (`mail/stil.mjs:25`, `mail/stil.mjs:30-38`, `mail/stil.mjs:132`).
  - Werk: doorgestuurd of een collega in het gesprek, of de weging zag werk, of er is een werkitem; door AI of regel weggezet alleen als hij doorstuurde; zonder intern bericht alleen bij een echte klant (contactpersoon of maildomein van een actieve klant) (`mail/stil.mjs:133-136`).
  - Niets zolang de eenmalige aanvulling van Verzonden loopt (`mail/stil.mjs:27`, `mail/stil.mjs:112-114`, `mail/stil.mjs:159`).
  - Werkitem: soort doen, titel "Opvolgen: <onderwerp>", bron `stil`, 15 minuten, één per gesprek, versie en soort (`mail/stil.mjs:161-166`); de weging mag een onaangeroerd exemplaar vervangen (`mail/weging.mjs:504`).
  - Push (als er sleutels zijn): alleen op werkdagen, niet in de rust, hooguit `STIL_PUSH_PER_DAG` (3) en binnen het gedeelde dagbudget, één per zaak per `OPNIEUW_NA` (5) werkdagen, alleen naar de eigenaar met een toestel; de tekst noemt het bedrijf uit het domein, het onderwerp, het aantal werkdagen en bij wie, nooit mailtekst (`mail/stil.mjs:13-15`, `mail/stil.mjs:142-152`, `mail/stil.mjs:167-196`).
  - `werkdagenTussen` wordt ook gebruikt door `hr/cijfers.mjs:10`, `orders/orders.mjs:27`, `klanten/inkoop.mjs:10` en `offboarding/kern.mjs:13`.
- **Gegevens:** leest `gmail_sync_state`, `mail_threads`, `mailboxes`, `mailbox_grants`, `mail_weging`, `mail_bak`, `mail_messages`, `mail_afzender_regels`, `mail_werkitem`, `gebruiker`, `klant`, `klant_contact`, `app_users`, `push_toestel`, `push_bericht`; schrijft `mail_werkitem`, `push_bericht`, `push_toestel`.
- **Toets:** `mail/toets.mjs:2718` (Stille klantzaak).
- **Zekerheid:** `[gecontroleerd]`. `feitenVan` en `klantOpDomein` (`vandaag/wie.mjs`), `werkStil` en `stuurPush` (`push.mjs`) zijn hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stilRonde`, `stilleZaken`, `stilVan`, `KANDIDATEN`, `stilTekst` | `mail/stil.mjs:157`, `mail/stil.mjs:111`, `mail/stil.mjs:53`, `mail/stil.mjs:73`, `mail/stil.mjs:145` |
| De taak `mail-stil` | `server.mjs:2043` |

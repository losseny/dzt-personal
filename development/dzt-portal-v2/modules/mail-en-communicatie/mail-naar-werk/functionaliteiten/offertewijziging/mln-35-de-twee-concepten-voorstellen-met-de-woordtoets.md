# MLN-35 De twee concepten voorstellen, met de woordtoets op de eindklant

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het model maakt een kort antwoord aan de klant en een lijst vragen aan de leverancier. De code bouwt de mail aan de leverancier en keurt beide; de leverancier mag de eindklant nooit te zien krijgen.
- **Stand in v1:** onderdeel van de uitvoering (MLN-36); `stelVoor` schrijft zelf niets (`mail/offertewijziging.mjs:178-181`). `[gecontroleerd]`.
- **Wie:** geen gebruiker. De naam in de prompt is de eerste editor van de mailbox, anders een vaste voornaam (`mail/offertewijziging.mjs:183-188`; naam niet overgenomen).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `stelVoor` (`mail/offertewijziging.mjs:182-223`), `zoekInkoopgesprek` (`mail/offertewijziging.mjs:158-172`), `wijzigPrompt` (`mail/offertewijziging.mjs:123-145`), `keurKlanttekst` (`mail/offertewijziging.mjs:113-117`), `klantWoordenVoor` (`mail/offertewijziging.mjs:77-82`), `keurVragen` (`mail/offertewijziging.mjs:89-99`), `leverancierTekst` (`mail/offertewijziging.mjs:102-106`), `tekstSchoon` (`mail/offertewijziging.mjs:109`).
- **Regels:**
  - Een privégesprek: niets (`mail/offertewijziging.mjs:187`). Het bericht moet nog het nieuwste zijn (`mail/offertewijziging.mjs:190-191`).
  - Het inkoopgesprek: via het offertedossier (`offerte_inkoop.gmail_thread`), anders een eigen verzonden "Prijsaanvraag" na het eerste klantbericht met een typenummer uit het klantgesprek; alleen met een antwoord van buiten DZT en buiten de klant; het gesprek waarin de leverancier het laatst antwoordde (`mail/offertewijziging.mjs:152-172`). Een privé-inkoopgesprek telt niet (`mail/offertewijziging.mjs:196`).
  - Het model: `sonnet`, time-out drie minuten, zonder gereedschap; de laatste vier klantberichten (eigen deel, hooguit 4000 tekens) en het laatste antwoord van de leverancier, tussen tags die de mail niet kan openen of sluiten (`mail/offertewijziging.mjs:119-121`, `mail/offertewijziging.mjs:175-176`, `mail/offertewijziging.mjs:182`, `mail/offertewijziging.mjs:201`).
  - Klanttekst: gekeurd met `keurConcept` (bedragen, datums, tijden) en daarna geen toezegging zoals een vaste prijs of garantie (`mail/offertewijziging.mjs:111-117`, `mail/offertewijziging.mjs:203-205`). Ontvangers: allen beantwoorden (`mail/offertewijziging.mjs:204`).
  - Verboden woorden: namen en domeinen van iedereen van buiten in het klantgesprek, woorden met een hoofdletter uit het onderwerp en codes uit de klantmails die geen typenummer zijn, behalve wat de leverancier al kent (namen en domeinen van de klant blijven verboden) (`mail/offertewijziging.mjs:72-82`).
  - Vragen: hooguit acht, elk 10 tot 300 tekens; een vraag valt weg bij een verboden woord, een bedrag, een link of adres, een locatiewoord, een eigennaam die de leverancier niet kent of een onbekende code (`mail/offertewijziging.mjs:84-99`).
  - De mail aan de leverancier heeft een vaste opbouw met de vragen genummerd en per regel prijs en levertijd; daarna nog eens de hele tekst gekeurd (`mail/offertewijziging.mjs:101-109`, `mail/offertewijziging.mjs:214-216`).
  - De uitkomst geeft codes, zoals `geen_leverancier`, `klant_<code>`, `leverancier_<code>`, `vragen_weg:<n>` (`mail/offertewijziging.mjs:197`, `mail/offertewijziging.mjs:205`, `mail/offertewijziging.mjs:215-219`).
- **Gegevens:** leest `mail_messages`, `mail_threads`, `mailboxes`, `app_users`, `mailbox_grants`, `offerte`, `offerte_inkoop`.
- **Toets:** `kantoor/toets-prijsaanvraag.mjs:111-118` (woordtoets en vragen).
- **Zekerheid:** `[gecontroleerd]`. `keurConcept`, `priveGesprek`, `eigenDeel`, `klantWoorden`, `LOCATIE` en `LEVERANCIERS` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stelVoor`, `zoekInkoopgesprek` | `mail/offertewijziging.mjs:182`, `mail/offertewijziging.mjs:158` |
| `klantWoordenVoor`, `keurVragen`, `keurKlanttekst` | `mail/offertewijziging.mjs:77`, `mail/offertewijziging.mjs:89`, `mail/offertewijziging.mjs:113` |
| De droogloop | `scripts/droogloop-offertewijziging.mjs:5` |

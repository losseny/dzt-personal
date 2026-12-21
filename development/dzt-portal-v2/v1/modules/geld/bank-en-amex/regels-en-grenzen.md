# Bank en AMEX: regels en grenzen

**Module:** [Bank en AMEX](bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Geld alleen voor de eigenaar.** Bij het inloggen vallen rechten die met `geld.`, `bank.`, `factuur.` of `tarief.` beginnen weg voor elk account behalve dat van de eigenaar (`server.mjs:320-322`, `server.mjs:524`). De AMEX-routes kijken zelf naar de eigenaar en geven ieder ander 404, zodat ze voor hem niet bestaan (`amex/amex.mjs:361`); inlezen en koppelen in `ritten.mjs` geven 403 (`ritten.mjs:169`, `ritten.mjs:385`). Op het portaal staan de routes alleen in de lijst voor de eigenaar (`server.mjs:301-303`).
- **Nooit dubbel.** Een bankbestand, afschrift of regel dat er al is, wordt overgeslagen op een sleutel (`bank.mjs:152-159`, `bank.mjs:230-236`); hetzelfde voor AMEX (`ritten.mjs:403-404`, `amex/pdf.mjs:99-101`). Een factuur hangt aan hooguit één banktransactie (`migraties/021-bank-en-geld.sql:50`); een AMEX-regel aan hooguit één rit en één bon (`migraties/017-ritten-export-factuur-amex.sql:60`, `migraties/019-declaraties.sql:27`).
- **Koppelen alleen bij het hele bedrag.** Een bijschrijving gaat alleen aan een factuur bij het exacte open bedrag (`bank.mjs:191`).
- **Een voorstel deelt nooit in.** Het model vult alleen de kolommen `voorstel_*`; de soort zet alleen een klik of een vaste regel (`amex/amex.mjs:304-309`, commentaar `amex/amex.mjs:6-7`).
- **Een handmatige keuze wordt nooit overschreven.** Vaste regels en voorstellen schrijven alleen waar `soort IS NULL` (`amex/amex.mjs:117`, `amex/amex.mjs:123`, `amex/amex.mjs:148`, `amex/amex.mjs:307`). De eerdere keuze telt alleen keuzes met de bron `hand` (`amex/amex.mjs:137-139`).
- **Na vergoed ligt de periode vast.** Indelen, de begindag en het betaalbestand geven 409 (`amex/amex.mjs:415`, `amex/amex.mjs:519`, `amex/amex.mjs:485`).
- **Een half overzicht gaat de deur niet uit.** Downloaden, naar Drive, de mail, het betaalbestand en vergoed zetten vragen dat elke regel van de periode is ingedeeld (`amex/amex.mjs:459`, `amex/amex.mjs:469`, `amex/amex.mjs:483`, `amex/amex.mjs:504`, `amex/fleurmail.mjs:48`).
- **Het portaal betaalt nooit.** Het maakt hooguit een SEPA-bestand dat de eigenaar zelf bij de bank tekent (commentaar `amex/amex.mjs:7-8`, `amex/amex.mjs:479-491`).
- **Een PDF die niet sluit wordt niet ingelezen.** (`amex/pdf.mjs:103-104`). Een bankafschrift dat niet sluit wordt wel ingelezen en gemeld (`bank.mjs:245-247`).
- **Privé naar het model.** Van privé ingedeelde regels gaat alleen een aantal naar het model, nooit de regel; van de agenda alleen zakelijke items (`amex/amex.mjs:253`, `amex/amex.mjs:258`). Het overzicht toont van privé alleen een totaal (`amex/amex.mjs:85`, `amex/amex.mjs:99`).
- **Excel zonder formules.** Tekst staat als `inlineStr` (`amex/xlsx.mjs:40`); de CSV zet een apostrof voor een cel die als formule zou kunnen werken (`amex/amex.mjs:71-75`).
- **Idempotentie.** Een POST vraagt een Idempotency-Key; dezelfde sleutel geeft het eerste antwoord (`server.mjs:1133-1140`). De schermen sturen er een mee (`sales/schermen.js:1009`, `sales/schermen.js:1140`).

## Audit-acties

| Actie | Waar |
|---|---|
| `bank.import` | `bank.mjs:244` |
| `bank.gekoppeld`, `bank.autogekoppeld` | `bank.mjs:196` |
| `geld.ingedeeld` | `bank.mjs:326` |
| `amex.import`, `amex.gekoppeld` | `ritten.mjs:411`, `ritten.mjs:433` |
| `amex.ingedeeld` | `amex/amex.mjs:428` |
| `amex.voorstel_nee` | `amex/amex.mjs:451` |
| `amex.naar_fleur` | `amex/amex.mjs:476` |
| `amex.vergoeding_weg`, `amex.vergoed` | `amex/amex.mjs:499`, `amex/amex.mjs:508` |
| `amex.begindag`, `amex.instelling` | `amex/amex.mjs:521`, `amex/amex.mjs:528` |

In de audit van AMEX staan alleen ids, codes en aantallen (commentaar `amex/amex.mjs:8`). Geen audit bij `POST /api/amexvoorstel`, `GET /api/amexbetaling`, `pasRegelsToe`, `deelIn` en de mail.

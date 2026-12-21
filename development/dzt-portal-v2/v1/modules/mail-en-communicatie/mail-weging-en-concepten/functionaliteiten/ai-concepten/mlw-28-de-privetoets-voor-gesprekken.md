# MLW-28 De privétoets voor gesprekken

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voordat berichten naar een model gaan, toetst de code of een gesprek privé is: privé gewogen, een privé-onderwerp of een reisgesprek. Twijfel telt als privé.
- **Stand in v1:** aan (`mail/concepten-ai.mjs:347-366`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `priveGesprek` (`mail/concepten-ai.mjs:351-353`), `priveGesprekken` (`mail/concepten-ai.mjs:355-359`), `priveSet` (`mail/concepten-ai.mjs:360-366`); de vaste woordtoets `lijktPrive` (`mail/acties.mjs:88-98`). Gebruikt in deze module (`mail/concepten-ai.mjs:382`, `mail/concepten-ai.mjs:406`, `mail/concepten-ai.mjs:487`, `mail/stapel.mjs:230`) en door `scherm/routes.mjs:21` en `dag/routes.mjs:38`.
- **Regels:** privé als een weging van het gesprek privé is, het onderwerp de vaste toets raakt of een van de laatste vier berichten (elk hooguit 4000 tekens) eruitziet als reis (`mail/concepten-ai.mjs:361-365`). `priveGesprekken` geeft bij een fout alle ids terug (`mail/concepten-ai.mjs:354-358`). `lijktPrive`: een vaste lijst woorden over verhuizen en woning, plus "bod op" aan het begin van een woord (`mail/acties.mjs:89-98`).
- **Gegevens:** leest `mail_threads`, `mail_weging`, `mail_messages`.
- **Toets:** `mail/toets.mjs:2974` (reismail); geen apart blok gevonden voor `priveGesprekken`.
- **Zekerheid:** `[gecontroleerd]`; `lijktReis` is hier niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `priveGesprek`, `priveGesprekken`, `priveSet`, `lijktPrive` | `mail/concepten-ai.mjs:351`, `mail/concepten-ai.mjs:355`, `mail/concepten-ai.mjs:360`, `mail/acties.mjs:94` |

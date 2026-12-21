# Rinkel: toetsen

**Module:** [Rinkel](rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `rinkel/toets.mjs` | ja (`package.json:18`); los met `npm run toets:rinkel` (`package.json:71`) | `normaal` (`rinkel/toets.mjs:6-9`); `wieBelt` met klantnummer, contactnummer, gedeeld nummer, contact zonder klant en onbekend nummer (`rinkel/toets.mjs:12-19`); de app kan geen sleutel maken (`rinkel/toets.mjs:40`); `sleutel` met goed adres, vreemd adres, geen adres, ingetrokken sleutel en te kort pad (`rinkel/toets.mjs:44-48`); inkomend en opnemen met één regel in de inbox (`rinkel/toets.mjs:51-55`); dezelfde gebeurtenis opnieuw (`rinkel/toets.mjs:56-58`); `geen_klant`, `onbekend_gesprek`, `onbekende_opnemer` (`rinkel/toets.mjs:60-63`); geen nummer in `rinkel_gesprek` (`rinkel/toets.mjs:64`); `geen_id` en `onbekend_soort` (`rinkel/toets.mjs:65-66`); opruimen na een dag (`rinkel/toets.mjs:67-70`) |

De toets gebruikt een eigen database in het toetscluster (`rinkel/toets.mjs:1`, `rinkel/toets.mjs:21-23`). In de toets staan namen en
e-mailadressen als proefgegevens (`rinkel/toets.mjs:13`, `rinkel/toets.mjs:32-33`; namen niet overgenomen). `bouwpoort.json:73` telt voor
`rinkel/toets.mjs` het getal 2 in de nulmeting van vaste datums in toetsen (`bouwpoort.mjs:6`).

Wat de toetsen niet dekken, voor zover te zien: de route in `server.mjs:1445-1452` (eerst 200, dan verwerken; de grens van 4096 bytes; het
antwoord bij weigering); de klantdata uit `klantData` zelf (de toets geeft vaste data mee, `rinkel/toets.mjs:42`); het script `scripts/rinkel.mjs`;
de volgorde waarin Rinkel de twee gebeurtenissen stuurt; een contactnaam bij meer contactpersonen van dezelfde klant met hetzelfde nummer.

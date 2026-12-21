# Werk-scherm: open vragen en niet onderzocht

**Module:** [Werk-scherm](werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Voor een mens.**

1. Staan `portaal.offline`, `portaal.offline.team` en accounts met `portaal.offline.account:<id>` in productie aan?
2. Mag een partner de engineering van zijn project openen (knelpunt 3)?
3. Mag een engineer offline de IP-adressen van zijn eigen project hebben? Volgens `CLAUDE.md:2400-2402` is dat een open vraag; tot dan nooit.
4. Is de naam van de app Service of Support (manifest en iPhone tegenover de titel)?
5. Hoe vaak wordt offline in het veld gebruikt en op welke toestellen? De documentatie noemt geen proef op een echte telefoon.

**Buiten de code.**

6. De stand van de vlaggen `werk` en `werk.schrijver` in productie.
7. Of de Access-apps van `service.` en `projecten.` (`support_aud`, `projecten_aud`) zijn ingericht.

**Niet onderzocht in deze module.**

8. De schermen van Service en Projecten in `werk/scherm.js` (beschreven door die modules).
9. De volledige schermen van documentatie (`werk/scherm.js:2297-3218`), de klantkaart (`werk/scherm.js:760-922`) en de chat (`werk/scherm.js:4600-4692`): alleen de koppen en de aanroepen zijn gelezen.
10. `dzt-schil.js` (`dztDeel`, `dztOffline.na`), `opslot.js`, `inbox.js`, `schilwerker.js` en `portaal/sw.js`.
11. Welke schakelaar de lagen van de documentatie aanzet (`r.punten`, `werk/scherm.js:2345-2348`).
12. Welke MCP-tools via de routes van Werk lopen.

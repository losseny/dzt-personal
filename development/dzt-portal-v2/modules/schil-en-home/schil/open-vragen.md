# Schil: open vragen en niet onderzocht

**Module:** [Schil](schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden (Dennie, Losseny):

- Staan `portaal.offline`, `portaal.offline.team` en `mcp.stijl` in productie aan? Voor welke accounts bestaat `portaal.offline.account:<id>`?
- Is het de bedoeling dat Kies je dashboard niet in het portaalmenu staat (`dzt-schil.js:684`)?
- Moet een groep in het menu zonder eigen keuze dicht beginnen, of open voor Werk en Sales zoals het commentaar zegt (`dzt-schil.js:897`, `dzt-schil.js:908`)?
- Worden de documenten in huisstijl gebruikt? Door wie? Hoeveel er zijn toont alleen `npm run stijl -- stand` op de server.
- Horen `/api/huisstijl` en `/api/stijlmail` op de host van het portaal te bestaan (`server.mjs:267`)?
- Waar komt `iconen/logo-wit.png` vandaan? Wie houdt het bij?
- Wie mag de keuze `dzt-licht` zetten en via welk scherm?
- Staan de portaalonderdelen van `dzt-app.css` ook in de repo `dzt-style`, op welke tak (de documentatie noemt `rustig-sober`, `docs/DESIGN_SYSTEM.md:11`)?

Wat buiten de code ligt:

- De repo `dzt-style` zelf en of de kopieën in het portaal gelijk zijn aan de nieuwste stand daar.
- De plannen in `plannen/` waar de commentaren naar verwijzen.
- Hoe de schil zich gedraagt op echte toestellen (de lichte stand, de werker, de opslag die vol raakt).

Niet onderzocht in deze module:

- De routes waar de schil alleen aanroeper van is (feedback, zoeken, Vraag DZT, Volgende, chat, mail, profiel, werk): die horen bij hun eigen module.
- Welke paden Home en Learning aan `dztOffline.pagina` geven.
- `docs/dzt-stijl-norm.md` (460 regels), `docs/dzt-stijl-plan.md`, `docs/DESIGN_SYSTEM.md` buiten de regels die zoeken opleverde, `huisstijl/merkspec.md` buiten de koppen, `huisstijl/voorbeeld-roadmap.html` en `huisstijl/mail-maak.mjs.txt` buiten de eerste twaalf regels.
- `dzt-app.css` regel voor regel: gelezen zijn de koppen van de onderdelen en de regels die in [schil.md](schil.md) staan.
- `factuur_pdf.mjs` (`maakPdf`), `sw.js` van Command en de werkers `portaal/sw.js` en `learning/sw.js` buiten de aanroep van `dztSchilwerker`.
- Of de rol stagiair op `app.dztechnologies.dev` de routes van de huisstijl mag (`STAGIAIR_ROUTES`, `server.mjs:327`) `[onbekend]`.

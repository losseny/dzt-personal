# Klant MY Sherpa: Paxton Net2 en Entry

**Stand:** 15 december 2026 (samengevat uit het [logboek](logboek.md) door Claude, 16 december 2026).

- **Gedaan:** Net2 op v7 (14 december 2026), verhuisd naar de nieuwe NUC (15 december 2026); beide Entry-panelen op 4.02.16916.
  Ticket SER-849 staat op klaar. Kennis staat in het portaal ([overzicht](../../intern/tools/paxton/paxton.md) §3a).
- **Open:** het servicerapport (versie 7) is naar Dennie gestuurd, nog niet naar de CTO ([rapport](rapport/rapport.md)). De oude
  NUC blijft voorlopig aan: de chief engineer overlegt met de CTO.

**Waarom dit bestand bestaat:** het begin van het dossier: de stand, de open acties en waar de rest staat. Tot
16 december 2026 stond alles in dit ene bestand; het is toen opgesplitst per onderwerp.

## Waar staat wat

Verwijst een oud bestand naar "§2s" of een ander nummer, zoek het hier op.

| Onderwerp | Bestand | § |
|---|---|---|
| Contact met de klant, WhatsApp-groep, tijdsverschil | [contact.md](contact.md) | "Contact met de klant" |
| IT-documentatie van het schip | [it-documentatie-schip.md](it-documentatie-schip.md) | 2a |
| De opdracht, vragen vooraf, stand tot 6 december 2026 | [net2/opdracht.md](net2/opdracht.md) | 1, 2, 2b, 2c, 2d, 3, 4 |
| Verkenning van de oude en de nieuwe NUC, TeamViewer | [net2/verkenning.md](net2/verkenning.md) | 2g, 2h, 2i |
| Wat Paxton zegt: documentatie, training, support | [net2/antwoorden-van-paxton.md](net2/antwoorden-van-paxton.md) | 2f, 2m, 2o |
| **Plan Entry en de update naar v7** (het laatste plan hiervoor) | [net2/plan-update-naar-v7.md](net2/plan-update-naar-v7.md) | 2s |
| **Plan verhuizing naar de nieuwe NUC** (het laatste plan hiervoor) | [net2/plan-verhuizing-nieuwe-nuc.md](net2/plan-verhuizing-nieuwe-nuc.md) | 2t |
| Plan week 50 (6 december) | [net2/eerdere-plannen/2026-12-06-plan-week-50.md](net2/eerdere-plannen/2026-12-06-plan-week-50.md) | 2e |
| Draaiboek overstap (8 december) | [net2/eerdere-plannen/2026-12-08-draaiboek-overstap.md](net2/eerdere-plannen/2026-12-08-draaiboek-overstap.md) | 2j |
| Runbook van Dennie gaat voor (9 december) | [net2/eerdere-plannen/2026-12-09-runbook-dennie-gaat-voor.md](net2/eerdere-plannen/2026-12-09-runbook-dennie-gaat-voor.md) | 2k |
| Plan van aanpak, met uitkomsten A1 en C1 (9 december) | [net2/eerdere-plannen/2026-12-09-plan-van-aanpak.md](net2/eerdere-plannen/2026-12-09-plan-van-aanpak.md) | 2l |
| Plan: oude NUC naar v7 (11 december) | [net2/eerdere-plannen/2026-12-11-plan-v7-oude-nuc.md](net2/eerdere-plannen/2026-12-11-plan-v7-oude-nuc.md) | 2n |
| Plan: 6.09 (11 december) | [net2/eerdere-plannen/2026-12-11-plan-6-09.md](net2/eerdere-plannen/2026-12-11-plan-6-09.md) | 2p |
| Stand: v7 en de installateurscode (11 december) | [net2/eerdere-plannen/2026-12-11-stand-v7-en-installateurscode.md](net2/eerdere-plannen/2026-12-11-stand-v7-en-installateurscode.md) | 2q |
| Plan: v7, eerst Entry (11 december) | [net2/eerdere-plannen/2026-12-11-plan-v7-eerst-entry.md](net2/eerdere-plannen/2026-12-11-plan-v7-eerst-entry.md) | 2r |
| Ticket SER-849 | [2026-12-03-ser-849-paxton-net2.md](2026-12-03-ser-849-paxton-net2.md) | |
| Servicerapport voor de klant | [rapport/rapport.md](rapport/rapport.md) | |
| Mail, en bronnen (WhatsApp, nametingen, foto's) | `mail/`, `bronnen/` | |
| Wat er wanneer gebeurde | [logboek.md](logboek.md) | Logboek |

> **Let op bij §5:** de kolom "Stand" is sinds de uitvoering niet bijgewerkt; bijna alles staat nog op "open" (gevonden,
> Claude, 16 december 2026). Losseny bevestigt wat dicht kan.

## 5. Acties

| Id | Actie | Wanneer | Eigenaar | Stand |
|---|---|---|---|---|
| SH-01 | ~~Bij Dennie de vragen P-1 tot en met P-5 en P-7 navragen~~ De ETO benaderen, de groep aanmaken en daarna de vragen stellen (zie "Contact met de klant") | deze week | Losseny | open |
| SH-03 | De wachtwoorden uit de IT-documentatie opvragen bij Dennie en in Bitwarden zetten (niet in deze repo) | vóór de klus | Losseny | klaar (gemeld door Losseny, 18 december 2026) |
| SH-04 | Controles C-1 tot en met C-4 (§2a) doen vóór het installeren; uitkomst in de tabel van §2a (C-5) | vóór de klus | Losseny en Jona | open |
| SH-05 | Ticketgegevens nalopen, inloggen op de NUC, gegevens verifiëren en een back-up maken (B28, "eventueel vandaag") | 3 december 2026 | Losseny | open |
| SH-06 | Met de CTO afstemmen (P-11) en dit documenteren in het portaal (B28); op 6 december 2026 nog niet gebeurd (Losseny) | ~~4 december 2026, middag~~ 7 december 2026 | Losseny | open |
| SH-08 | Via TeamViewer op de oude en de nieuwe NUC inloggen en verkennen (maandag, alleen kijken); **vóór de eerste echte handeling de back-up van de Net2-database** en een kopie van de oude NUC af (besluit Losseny, 6 december 2026) | verkennen 7 december 2026; back-up 8 december 2026 | Losseny (en Jona) | open |
| SH-09 | Ticket SER-849 in het portaal koppelen aan de klant en het project "MY Sherpa" (zoals SER-887 op 8 december 2026), zodat de uren van de Net2-klus op het project komen. Via Claude kan dat niet; zelf in het portaal | later (besluit Losseny, 8 december 2026) | Losseny | open |
| SH-10 | In het portaal bij het project "MY Sherpa" de toegangsregel "TeamViewer" met de map **MY-815-SHERPA** toevoegen (zoals Dennie bij de andere schepen deed). De plek in het portaal is niet gevonden; kijken bij MY Siran of Henz, of Dennie vragen. Al gedaan op 9 december 2026: aliassen MY815 en MY-815-SHERPA bij het project, en een regel in het projectlog | later (besluit Losseny, 9 december 2026) | Losseny | open |
| SH-07 | Teams-overleg van een half uur met z'n vieren over de Sherpa (B28) | 4 december 2026, rond 15:00 | Dennie plant; Losseny neemt deel | open |
| SH-02 | De klus inplannen en uitvoeren, ~~niet op dinsdag 8 december 2026 (KNHS)~~ (vervallen, 6 december 2026); volgens B28 op een **avond**, niet op een vrijdagmiddag; *voorstel* woensdag 9 december 2026 (§2e) | woensdag 9 december 2026, avond; uitwijk week van 14 december 2026 | Losseny en Jona (uitvoering), Dennie (leiding) | open |

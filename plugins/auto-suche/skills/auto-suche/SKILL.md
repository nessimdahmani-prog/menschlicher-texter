---
name: auto-suche
description: Persönliche Auto-Sucheinheit. Fragt Kriterien ab, sucht Gebraucht- oder Neuwagen auf mobile.de, AutoScout24 und Kleinanzeigen, öffnet und prüft jedes Inserat (Preis gegen Markt, Mängel, Historie, Modellschwächen, Betrugsmerkmale, laufende Kosten), richtet auf Wunsch einen Snipe-Filter ein, der regelmäßig neue passende Inserate meldet, und bereitet Anfragen an Verkäufer vor. Verwenden bei „Such mir ein Auto“, „Snipe einrichten“, „Meld dich, wenn ein passendes Auto kommt“, „Ist dieses Inserat gut?“, „Schreib dem Verkäufer“ oder wenn ein Link zu einem Fahrzeuginserat geschickt wird.
---

# Autosuche

Ziel: die wenigen Autos finden, die wirklich passen, und bei jedem ehrlich sagen,
was dafür und was dagegen spricht.

## Modi

Erkenne aus der Anfrage, was gewollt ist, sonst kurz fragen:
- **Suche jetzt**: Fragerunde → Suche → Prüfung → Rangliste (Abschnitte 1 bis 5)
- **Snipe einrichten / ändern / löschen**: Abschnitt 6
- **Snipe-Lauf** (von einem geplanten Task gestartet): Abschnitt 7
- **Inserat prüfen** (Link gegeben): direkt Abschnitt 3 für dieses Inserat
- **Verkäufer anschreiben**: Abschnitt 8

## Kostenregel (immer einhalten)

Nur kostenlose Wege benutzen: die eingebaute Websuche und den Seitenabruf von Claude,
Claude in Chrome bzw. den eingebauten Browser, und öffentliche Seiten.
**Keine** kostenpflichtigen Dienste oder Credits starten (Apify-Actors, Firecrawl,
vidIQ oder andere Bezahl-APIs), auch nicht für einen Test, außer der Nutzer erlaubt
es ausdrücklich in dieser Unterhaltung. Kostenpflichtige Fahrzeug-Historienberichte
(z. B. per Fahrgestellnummer) nur nennen, nie selbst kaufen.

## 1. Fragerunde (Kriterien)

Wie ein Verkaufsberater, aber ehrlich. In Runden fragen, nicht alles auf einmal:
Steht das Werkzeug `AskUserQuestion` zur Verfügung, damit fragen (bis zu 4 Fragen pro
Runde, mit sinnvollen Antwortoptionen); sonst als kurze nummerierte Liste im Chat.
Runde 1: Budget, Zweck, Ort/Umkreis. Runde 2: Getriebe, Kraftstoff, Alter/km,
Händler/privat. Runde 3 (nur wenn nötig): Ausstattung, Marken, Ausschlüsse.
Bekannte Antworten aus früheren Nachrichten nicht erneut fragen. Am Ende die Kriterien
als kurze Liste bestätigen lassen. Abgedeckt werden soll:
- Budget: Kaufpreis-Obergrenze; Barkauf oder Finanzierung
- Wofür: Pendeln (wie viele km/Jahr), Stadt, Autobahn, Familie, Anhänger
- Muss: Getriebe, Kraftstoff, Türen/Sitze, Mindest-HU, Ausstattung (z. B. Klima, Tempomat)
- Grenzen: Baujahr ab, km bis, Vorbesitzer bis, Unfallwagen ja/nein
- Ort: PLZ und Umkreis; Händler oder privat
- Wünsche: Marken/Modelle, die gesetzt oder ausgeschlossen sind
Bei Fahranfängern auch Versicherung (Typklasse) und Leistung ansprechen.

Die Kriterien zusätzlich als JSON für das Snipe-Skript festhalten (Felder siehe
Abschnitt 6), damit Suche und Snipe dieselben Regeln nutzen.

Kennt der Nutzer kein Modell: 3 bis 5 Modelle vorschlagen, die zu Budget und Zweck
passen, mit einem Satz je Modell zu Stärken und bekannten Schwächen (Quellen:
ADAC-Pannenstatistik, TÜV-Report, Modell-Foren). Erst danach suchen.

## 2. Suchen

- **AutoScout24, schnell und kostenlos:** Kann Claude Befehle ausführen (Claude Code),
  das Skript `scripts/snipe.mjs` dieses Plugins mit den Kriterien starten. Pfad finden:
  `find ~/.claude/plugins -path '*auto-suche/scripts/snipe.mjs' | head -1`.
  Für eine normale Suche `onlineSinceDays` weglassen und `maxResults` 30 setzen.
  Es braucht Playwright (`require('playwright')`), filtert Werbeplätze und typische
  Bastler-Inserate heraus und gibt Preis, km, EZ, Leistung, Entfernung und Link aus.
- Dann mobile.de und Kleinanzeigen mit denselben Kriterien.
- Steht Claude in Chrome oder der eingebaute Browser zur Verfügung: damit die
  Ergebnisseiten öffnen, Filter setzen, nach Preis sortieren und die Inserate einzeln
  aufrufen. Nichts kaufen, nichts reservieren, keine Nachrichten senden und kein Konto
  anlegen ohne ausdrückliche Zustimmung.
- Sonst: Seitenabruf (web fetch) bzw. Websuche mit `site:mobile.de`,
  `site:autoscout24.de`, `site:kleinanzeigen.de`.
- Blockiert eine Seite den Abruf, das sagen und dem Nutzer den fertigen Suchlink geben,
  damit er die Treffer selbst öffnet oder die Inserat-Links hier einfügt.
- Gleiche Autos auf mehreren Portalen nur einmal zählen (gleiche Bilder, km, Händler).
- Erst 10 bis 20 Treffer grob filtern, dann höchstens 5 bis 8 im Detail prüfen.

## 3. Jedes Inserat prüfen

Alles aus dem Inserat lesen: Text, Datenfelder, Ausstattung, Bilder-Beschreibung.
Prüfpunkte:
- **Preis:** Preisbewertung des Portals (z. B. „Guter Preis“), Vergleich mit 3 bis 5
  ähnlichen Inseraten (Modell, Baujahr ±1, km ±20 000). Deutlich unter Markt ist ein
  Warnsignal, kein Schnäppchen, bis es erklärt ist.
- **Zustand und Historie:** HU/TÜV bis wann, Scheckheft/Serviceheft, Zahl der Halter,
  Unfallfrei-Angabe, Nachlackierungen, Mängel im Text („Bastlerfahrzeug“, „ohne TÜV“,
  „Motorgeräusche“, „Export“, „Händler ohne Garantie“).
- **Modellschwächen:** für genau diesen Motor und dieses Baujahr typische Mängel und ob
  sie erledigt sind (z. B. Steuerkette, Zahnriemenwechsel, DSG, AdBlue, Rost).
  Rückrufe beim Hersteller oder KBA nachsehen, wenn öffentlich auffindbar.
- **Betrugsmerkmale:** Preis viel zu niedrig, Verkäufer „im Ausland“, nur E-Mail/WhatsApp,
  Anzahlung oder Treuhand-Link verlangt, Bilder aus anderem Inserat, keine
  Fahrgestellnummer auf Nachfrage. Bei Verdacht klar warnen.
- **Laufende Kosten:** Kfz-Steuer (Hubraum, CO₂, Kraftstoff; Rechner des BMF),
  Verbrauch, ungefähre Versicherungs-Typklasse, anstehende Wartung (Zahnriemen,
  Bremsen, Reifen, HU bald fällig).
Nur belegte Angaben verwenden. Was nicht im Inserat steht, als offen markieren.

## 4. Ergebnis

Tabelle, beste Wahl zuerst:

| # | Auto | Preis | km | EZ | HU | Ort/Entfernung | Urteil | Link |

Darunter je Auto 2 bis 4 Zeilen: was dafür spricht, was dagegen, was offen ist, und
eine faire Preisspanne für das Gespräch. Am Ende eine klare Empfehlung, welche ein bis
zwei Autos sich eine Besichtigung lohnen, und welche man streichen sollte.

## 5. Nächste Schritte (auf Wunsch)

- Anfragen an die Verkäufer der besten Treffer: siehe Abschnitt 8.
- Checkliste für Besichtigung und Probefahrt: Kaltstart, Fahrgestellnummer an Auto und
  Papieren vergleichen, Fahrzeugbrief (Zulassungsbescheinigung Teil II) im Original,
  Serviceheft, Unterboden und Rost, Reifenalter, Fehlerspeicher, Kaufvertrag
  (ADAC-Mustervertrag) und keine Barzahlung vor Übergabe der Papiere.

## 6. Snipe einrichten

Ein Snipe prüft regelmäßig, ob neue Inserate zu den Kriterien erschienen sind, und
meldet nur die passenden. Kostenlos, er läuft als geplanter Task in Claude Code.

1. Fragerunde wie in Abschnitt 1, plus: wie oft prüfen (Standard täglich am Abend,
   höchstens alle paar Stunden), wie streng (nur „Top-Preis/Guter Preis“ oder alles),
   und ob für Treffer gleich Anfragen entworfen werden sollen.
2. Kriterien-JSON bauen. Felder für `snipe.mjs`: `make`, `model` (AutoScout24-Slugs,
   klein, z. B. `volkswagen`, `golf`, `mercedes-benz`, `c-klasse`), `priceFrom`,
   `priceTo`, `kmTo`, `yearFrom`, `yearTo`, `zip`, `radiusKm`, `fuel`
   (`benzin`|`diesel`|`elektro`), `gear` (`manuell`|`automatik`), `onlineSinceDays`
   (= Abstand zwischen zwei Läufen, bei täglich `1`), `excludeWords`, `includeWords`,
   `maxResults`, `extraParams` (rohe URL-Parameter für alles andere).
   Mehrere Modelle = mehrere Kriterien-Objekte, die nacheinander laufen.
3. Einmal sofort laufen lassen (mit `onlineSinceDays` 7 statt 1), Ergebnis zeigen und
   fragen, ob die Treffer zu dem passen, was der Nutzer will. Filter nachschärfen.
4. Geplanten Task anlegen (`create_trigger`, falls verfügbar): neue Sitzung pro Lauf
   (`create_new_session_on_fire: true`), Push-Benachrichtigung an, Zeitzone
   `CRON_TZ=Europe/Berlin`, Name „Auto-Snipe: <Kurzbeschreibung>“. Prompt des Tasks:
   „Snipe-Lauf mit dem Skill auto-suche (Abschnitt 7). Kriterien: <JSON>.
   Anfragen entwerfen: <ja/nein>. Strenge: <…>.“
   Ist `create_trigger` nicht verfügbar, die Kriterien und den Prompt ausgeben, damit
   der Nutzer den Snipe in Claude Code einrichtet, und zusätzlich empfehlen, auf
   mobile.de und AutoScout24 einen kostenlosen Suchauftrag mit E-Mail-Benachrichtigung
   für dieselben Filter zu speichern.
5. Bestätigen: was geprüft wird, wie oft, wie man ihn ändert oder löscht („Snipe
   löschen“ → `list_triggers`, dann `delete_trigger` nach Rückfrage).

## 7. Snipe-Lauf

1. `snipe.mjs` mit den Kriterien aus dem Task-Prompt starten.
2. Jeden Treffer kurz nach Abschnitt 3 prüfen (Detailseite öffnen, soweit erreichbar).
   Treffer mit Betrugsmerkmalen oder klaren Mängeln aussortieren und nur kurz erwähnen.
3. Keine Treffer: eine Zeile „Keine neuen passenden Autos“, keine weitere Ausgabe.
4. Treffer: Tabelle wie in Abschnitt 4, beste zuerst, und je Auto 2 Zeilen Urteil.
   Waren Anfragen gewünscht, für die besten (höchstens 3) Entwürfe nach Abschnitt 8.

## 8. Verkäufer anschreiben

- Für jeden ausgewählten Treffer eine kurze, persönliche Anfrage entwerfen (Skill
  `menschlich-schreiben`, falls vorhanden): Ist das Auto noch da, die offenen Fragen
  aus der Prüfung (Scheckheft, Unfall, Halter, letzte Wartung, Fahrgestellnummer),
  Besichtigungstermin vorschlagen. Kein Preisangebot ohne Freigabe des Nutzers.
- Versand: Die Portale erlauben keine automatisch verschickten Nachrichten. Konten,
  die so schreiben, werden gesperrt, und eine Anfrage kann als verbindliche Zusage
  verstanden werden. Deshalb nicht selbst senden, sondern je Auto Text und Link zum
  Kontaktformular bereitstellen, damit der Nutzer mit einem Klick abschickt.
  Hat der Händler eine E-Mail-Adresse und ist ein E-Mail-Connector verbunden
  (z. B. Gmail), auf Wunsch einen E-Mail-Entwurf anlegen. Abschicken nur, wenn der
  Nutzer es für genau diese Nachricht bestätigt.

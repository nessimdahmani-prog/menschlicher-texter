---
name: auto-suche
description: Gebrauchtwagen oder Neuwagen nach den Kriterien des Nutzers suchen, Inserate auf mobile.de, AutoScout24 und Kleinanzeigen öffnen und gründlich prüfen (Preis gegen Markt, Mängel, Historie, typische Schwachstellen des Modells, Betrugsmerkmale, laufende Kosten) und eine Rangliste mit Fragen an den Verkäufer liefern. Verwenden bei „Such mir ein Auto“, „Ist dieses Inserat gut?“, „Welches Auto für X Euro?“, „Check den Link hier“ oder wenn ein Link zu einem Fahrzeuginserat geschickt wird.
---

# Autosuche

Ziel: die wenigen Autos finden, die wirklich passen, und bei jedem ehrlich sagen,
was dafür und was dagegen spricht.

## Kostenregel (immer einhalten)

Nur kostenlose Wege benutzen: die eingebaute Websuche und den Seitenabruf von Claude,
Claude in Chrome bzw. den eingebauten Browser, und öffentliche Seiten.
**Keine** kostenpflichtigen Dienste oder Credits starten (Apify-Actors, Firecrawl,
vidIQ oder andere Bezahl-APIs), auch nicht für einen Test, außer der Nutzer erlaubt
es ausdrücklich in dieser Unterhaltung. Kostenpflichtige Fahrzeug-Historienberichte
(z. B. per Fahrgestellnummer) nur nennen, nie selbst kaufen.

## 1. Kriterien klären

Fehlt etwas Wichtiges, einmal gesammelt nachfragen, sonst mit Annahmen arbeiten und
sie nennen:
- Budget: Kaufpreis-Obergrenze; Barkauf oder Finanzierung
- Wofür: Pendeln (wie viele km/Jahr), Stadt, Autobahn, Familie, Anhänger
- Muss: Getriebe, Kraftstoff, Türen/Sitze, Mindest-HU, Ausstattung (z. B. Klima, Tempomat)
- Grenzen: Baujahr ab, km bis, Vorbesitzer bis, Unfallwagen ja/nein
- Ort: PLZ und Umkreis; Händler oder privat
- Wünsche: Marken/Modelle, die gesetzt oder ausgeschlossen sind
Bei Fahranfängern auch Versicherung (Typklasse) und Leistung ansprechen.

Kennt der Nutzer kein Modell: 3 bis 5 Modelle vorschlagen, die zu Budget und Zweck
passen, mit einem Satz je Modell zu Stärken und bekannten Schwächen (Quellen:
ADAC-Pannenstatistik, TÜV-Report, Modell-Foren). Erst danach suchen.

## 2. Suchen

Suchlinks mit den Filtern bauen und öffnen. Reihenfolge: mobile.de, AutoScout24,
Kleinanzeigen.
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

- Nachricht an den Verkäufer mit den offenen Fragen (Skill `menschlich-schreiben`,
  falls vorhanden), kurz und höflich. Nur entwerfen, nicht selbst senden.
- Checkliste für Besichtigung und Probefahrt: Kaltstart, Fahrgestellnummer an Auto und
  Papieren vergleichen, Fahrzeugbrief (Zulassungsbescheinigung Teil II) im Original,
  Serviceheft, Unterboden und Rost, Reifenalter, Fehlerspeicher, Kaufvertrag
  (ADAC-Mustervertrag) und keine Barzahlung vor Übergabe der Papiere.

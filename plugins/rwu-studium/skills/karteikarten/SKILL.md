---
name: karteikarten
description: Karteikarten und Abfrage mit Wiederholung aus den eigenen Moodle-Unterlagen oder eingefügtem Material, dazu Lernplan bis zum Klausurtermin. Abfrage direkt im Chat, Export als CSV für Anki (kostenlos über AnkiWeb oder AnkiDroid) oder als PDF zum Ausdrucken. Verwenden bei „Mach mir Karteikarten“, „Frag mich ab“, „Vokabeln für Professional English“, „Begriffe für BWL lernen“, „Lernplan bis zur Klausur“ oder „Wiederhol mit mir“.
---

Funktioniert überall: im normalen Claude, in der App und in Claude Code. Braucht kein
zusätzliches Plugin. Ist der RWU-Moodle-Connector verbunden, wird das Material dort
geholt, sonst aus dem, was der Nutzer einfügt oder hochlädt.

## 1. Material

- Kurs und Thema klären. Mit `moodle_kurse`, `moodle_kursinhalt` und `moodle_datei` nur
  die passenden Dateien laden.
- Karten nur aus dem Material bauen, mit Quelle (Datei, Folie/Seite) auf jeder Karte.
  Nichts erfinden; ergänzt du etwas aus Allgemeinwissen, als „(ergänzt)“ markieren.

## 2. Karten bauen

- Eine Frage pro Karte, eine kurze, eindeutige Antwort. Keine Ja/Nein-Fragen.
- Arten mischen: Begriff → Definition, Formel → Bedeutung und Einheiten, „Warum …?“,
  kleine Rechenaufgabe mit Ergebnis, Englisch ↔ Deutsch bei Professional English.
- Standard 15 bis 30 Karten pro Thema; der Nutzer kann mehr oder weniger wollen.

## 3. Abfrage im Chat (Wiederholung)

- Eine Karte nach der anderen zeigen, Antwort des Nutzers abwarten, dann bewerten:
  richtig / teilweise / falsch, mit einem Satz warum.
- Falsch beantwortete Karten nach 3 bis 5 anderen Karten erneut stellen, teilweise
  richtige am Ende der Runde. Eine Karte gilt als sitzend nach zwei richtigen Antworten
  hintereinander.
- Nach jeder Runde: Anzahl richtig, Liste der schwachen Karten.
- Am Ende den Stand als kurze Liste ausgeben, die der Nutzer beim nächsten Mal wieder
  einfügen kann („Stand: Karte 4, 9, 12 noch unsicher“), weil der Chat sich das sonst
  nicht merkt.

## 4. Export (auf Wunsch)

- **AnkiDecks-Connector** (falls verbunden): macht aus einer Vorlesungs-PDF oder
  eingefügtem Text direkt eine .apkg-Datei mit Zitat und Seitenzahl pro Karte. Für
  eine Datei vom Gerät `open_upload`, für Text oder YouTube-Link
  `make_deck_from_text`. Fragt der Dienst nach Bezahlung, abbrechen und die
  kostenlose CSV unten nehmen.
- **Anki-CSV:** Datei mit zwei Spalten `Vorderseite;Rückseite` und Semikolon als
  Trennzeichen, UTF-8, Quelle in Klammern auf der Rückseite. Kurz erklären: In AnkiWeb
  (ankiweb.net, kostenlos) oder AnkiDroid über „Importieren“ laden, Trennzeichen
  Semikolon wählen. Anki übernimmt dann die Wiederholung in Abständen.
- **PDF zum Ausdrucken:** Tabelle Frage | Antwort, zum Falten in der Mitte.

## 5. Lernplan bis zur Klausur

- Klausurtermine erfragen oder in Moodle suchen (`moodle_termine` mit `tage: 120`,
  Ankündigungen). Unbekannte Termine als Annahme kennzeichnen.
- Stoff je Fach aus `moodle_kursinhalt` in Themen teilen, schwache Karten und Themen
  zuerst.
- Rückwärts planen: letzte 3 Tage vor jeder Klausur nur Wiederholung und eine
  Probeklausur (Skill `klausur-training`), davor Themenblöcke von 60 bis 90 Minuten.
  Freie Tage und feste Termine des Nutzers einbauen. Lieber realistisch als voll.
- Ausgabe als Tabelle Datum | Fach | Thema | Aufgabe; auf Wunsch als PDF.

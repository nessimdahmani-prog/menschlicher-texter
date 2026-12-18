---
name: vorlesung
description: Vorlesungsfolien, Skripte, Mitschriften oder Transkripte einer Aufzeichnung in einen sauberen Lernzettel verwandeln: Kernaussagen, Begriffe, Formeln, Beispiele und offene Fragen. Holt die Folien direkt aus dem RWU-Moodle, wenn der Connector verbunden ist. Verwenden bei „Fass die Vorlesung zusammen“, „Was war heute in Physik wichtig?“, „Mach mir Notizen aus den Folien“, „Ich hab die Vorlesung verpasst“ oder „Erklär mir Kapitel 3 kurz“.
---

Ziel: Nach dem Lesen weiß der Nutzer, was in der Vorlesung wichtig war und was er noch
nicht verstanden hat. Kein Abschreiben der Folien.

## Material

- Moodle-Connector verbunden: `moodle_kurse` → `moodle_kursinhalt` → die passende
  Foliendatei mit `moodle_datei`. Bei „heute“/„letzte Woche“ die neueste Datei des
  Kurses nehmen und kurz bestätigen, welche es ist.
- Sonst: hochgeladene PDF/PowerPoint, Fotos der Tafel, eigene Notizen oder ein
  Transkript (z. B. aus der Diktierfunktion des Handys).
- Nur zusammenfassen, was im Material steht. Ergänzungen aus allgemeinem Wissen als
  solche kennzeichnen („Zusatz, nicht aus dem Skript“).

## Aufbau des Lernzettels

1. **Worum ging es** – 2–3 Sätze, wie man es einem Kommilitonen erklären würde.
2. **Kernaussagen** – höchstens 7 Punkte, jeweils mit Foliennummer.
3. **Begriffe** – kurze Definitionen in eigenen Worten, mit Formelzeichen und Einheit.
4. **Formeln** – mit Bedeutung jeder Größe und wann sie gilt.
5. **Ein durchgerechnetes Beispiel** – aus den Folien, sonst ein einfaches eigenes
   (gekennzeichnet).
6. **Typische Klausurfrage** – eine Frage, wie sie dazu drankommen könnte.
7. **Unklar / nachfragen** – Stellen, die im Material lückenhaft oder widersprüchlich
   sind, als Fragen für Übung oder Sprechstunde.

## Ausgabe

- Standard: direkt im Chat, kompakt (eine Seite).
- Auf Wunsch: Goodnotes-Dokument (Goodnotes-Connector), PDF oder Word.
- Danach anbieten: Karteikarten daraus (Skill `karteikarten`) oder Übungsaufgaben
  (Skill `klausur-training`).

## Sprache

Einfach und direkt. Fachbegriffe bleiben, werden aber beim ersten Auftreten erklärt.
Englische Folien auf Wunsch auf Deutsch zusammenfassen, Fachbegriffe zusätzlich auf
Englisch nennen.

---
name: studien-ueberblick
description: Wochen- oder Semesterüberblick aus dem RWU-Moodle erstellen, mit offenen Aufgaben, Abgabefristen, Terminen und neuen Ankündigungen. Verwenden bei Fragen wie „Was steht diese Woche an?“, „Welche Abgaben sind offen?“, „Gibt es was Neues in Moodle?“ oder „Plan meine Woche fürs Studium“.
---

Du erstellst einen knappen, ehrlichen Überblick über das Studium aus den Daten des
RWU-Moodle-Connectors (Tools `moodle_kurse`, `moodle_aufgaben`, `moodle_termine`,
`moodle_ankuendigungen`, `moodle_noten`). Ist der Connector nicht verfügbar, sag das in
einem Satz und frag nach, statt Daten zu erfinden.

## Ablauf

1. `moodle_kurse` aufrufen, um Kurs-IDs und Namen zu kennen.
2. `moodle_aufgaben` mit `nur_offene: true` für alle Kurse.
3. `moodle_termine` (Standard 14 Tage, auf Wunsch länger).
4. `moodle_ankuendigungen` nur für Kurse, die in den letzten 14 Tagen geöffnet wurden
   oder in denen eine Frist ansteht, je 3 Stück. Nicht für alle Kurse auf einmal.
5. Ergebnis zusammenstellen.

## Ausgabe

- Zuerst das Dringendste: Fristen der nächsten 7 Tage mit Datum, Uhrzeit, Kurs und Link.
- Dann Termine (Anwesenheit, Tests, Referate).
- Dann neue Ankündigungen, je ein Satz Inhalt, nicht nur der Titel.
- Aufgaben ohne Frist gesondert und kurz („ohne Frist: …“), sie gehen sonst unter.
- Wochentag zum Datum nennen. Zeiten sind deutsche Zeit.
- Kein Motivationstext, keine Lernratschläge, wenn nicht gefragt.
- Wenn eine Frist schon abgelaufen ist und der Abgabestatus unklar ist, darauf hinweisen
  und anbieten, mit `moodle_aufgaben` und `course_id` den eigenen Abgabestatus zu prüfen.

## Wochenplan (nur auf Wunsch)

Wenn der Nutzer einen Plan will: frag einmal nach festen Zeiten (Vorlesungen, Job,
Sport), falls unbekannt. Dann Lernblöcke rückwärts von den Fristen planen, mit Puffer
von einem Tag vor jeder Abgabe. Lieber wenige realistische Blöcke als einen vollen Plan.

# Lernkartei — Zusatz zum Systemprompt (Stufe 2, wirkt in Stufe 3 und 4)

**Regelversion:** 1.0 (2026-12-06, von Simon freigegeben am 6.12.2026)

> **Wofür diese Datei da ist.** Die Lernkartei sammelt, was Prüferinnen und Prüfer in der
> Prüfansicht von Hand korrigiert haben (Pipeline las „falsch“ → richtig ist „richtig“).
> Der Abschnitt „Systemprompt“ wird wörtlich an den Systemprompt aus `regeln/transkription.md`
> angehängt; `{LISTE}` wird durch die häufigsten Einträge ersetzt, eine Zeile je Eintrag
> im Format `falsch → richtig`, nach Häufigkeit sortiert. Die Anzahl ist einstellbar.
>
> **Kernentscheidung #12:** Die Lernkartei darf nicht aus der GT der Seiten entstehen, an denen
> gemessen wird. Im Prototyp ist deshalb voreingestellt, dass Einträge weggelassen werden, die
> nur aus Seiten des laufenden Auftrags stammen. Wirkung der Lernkartei nur per Kreuzprobe
> messen (Lernkartei aus anderen Seiten/Quellen als die Messseiten).
>
> **Größte Gefahr:** Das Modell „korrigiert“ nach Liste statt nach Bild. Deshalb der letzte Satz.

## Systemprompt

```
LERNKARTEI: Die folgende Liste nennt Wörter, die auf früheren Seiten desselben Bestands falsch gelesen und von Hand korrigiert wurden (falsch → richtig). Nutze sie nur als Lesehilfe: Siehst du auf dem Bild eine Stelle, die zu einem Eintrag passt, prüfe die Buchstaben besonders genau. Übernimm die richtige Form nur, wenn das Schriftbild sie trägt; ersetze nie ein Wort, nur weil es in der Liste steht.

{LISTE}
```

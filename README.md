# Transkriptionspipeline

**Fähigkeit 1: Transkription handschriftlicher und maschinenschriftlicher Texte des 16. bis 19. Jahrhunderts**

Browser-Prototyp für die KI-gestützte Transkription historischer Archivalien. Eine einzige HTML-Datei, keine Installation.

▶ **Projektseite mit Start-Knopf:** https://simonschmitz3-89.github.io/Transkriptionspipeline/
▶ **Programm direkt:** https://simonschmitz3-89.github.io/Transkriptionspipeline/programm.html
⬇ **Herunterladen:** [`programm.html`](https://github.com/simonschmitz3-89/Transkriptionspipeline/raw/main/programm.html) speichern und doppelklicken.

Beide Wege führen immer zur neuesten Fassung. Der Prototyp wird laufend weiterentwickelt.

## Was sie kann
- PDF, JPEG, PNG oder ganze Ordner per Drag & Drop laden, auf Wunsch nur bestimmte Seiten („1-10“, „1-5, 8“)
- Datenschutzabfrage vor jedem Auftrag: Vorlagen nach 1870 oder mit Schutzgründen nur lokal (LM Studio)
- Erstlesung mit Gemini über Vertex AI oder die Gemini-API, optionale Nachkorrektur durch ein Modell einer anderen Familie
- Kostenvoranschlag vor dem Start, Kostenbremse während des Laufs
- Ergebnis als Word, Text oder JSON mit Herkunftsangaben; KI-Kennzeichnung nach EU-KI-Verordnung
- Prüfbericht mit Ampel je Seite und Stichprobenempfehlung, als CSV mit festen Spalten zum Sammeln
- Verschlüsselte Schlüsseldatei (`.lmkey`, AES-256-GCM), damit man Zugangsdaten nicht jedes Mal eintippen muss

## Datenschutz und Kosten
Die Seite läuft vollständig im Browser. Scans und Schlüssel gehen nur an die gewählten Dienste.
Die Cloud-Modelle sind kostenpflichtig und werden über das Konto des eingetragenen Schlüssels abgerechnet.
Schlüssel gehören nie in dieses Repository.

## Ändern
`index.html` ist die Projektseite. Das Programm nicht in `programm.html` bearbeiten, sondern in `vorlage.html`, danach `python baue.py programm.html` ausführen.
`baue.py` setzt die Modellanweisungen aus `regeln/` und pdf.js aus `vendor/` ein.

## Fremdcode
pdf.js 3.11.174 (Mozilla, Apache-2.0), siehe `vendor/pdfjs-3.11.174/LICENSE`.

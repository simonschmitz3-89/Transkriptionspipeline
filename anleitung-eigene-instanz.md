# Eigene Instanz der Transkriptionspipeline einrichten

Für Dienststellen (z. B. ein Archiv) und für Privatpersonen, die das Programm herunterladen und selbst betreiben möchten. Stand: 1.3.15, Januar 2027.

Grundsatz: Jede Instanz nutzt eigene Zugänge (eigenes Google-Cloud-Projekt, ggf. eigenes Transkribus-Konto). Niemand nutzt die Konten des Entwicklers.

## 1. Programm prüfen und ablegen

1. `programm.html`, `status.json` und `pruefsummen.txt` aus diesem Repository herunterladen.
2. Prüfsumme kontrollieren, z. B. unter Windows in der Eingabeaufforderung: `certutil -hashfile programm.html SHA256`. Der Wert muss mit `pruefsummen.txt` übereinstimmen.
3. Privat: die Datei einfach lokal öffnen (Doppelklick, Chrome, Edge oder Firefox). Dienstlich: auf einem Webserver der Dienststelle ablegen, z. B. im Intranet.

## 2. Vorher klären (nur dienstlich)

1. Entscheidung der Leitung (Risiken, Kosten, Beschaffung).
2. Votum der oder des Datenschutzbeauftragten (Verzeichnis der Verarbeitungstätigkeiten, Schwellwertanalyse, Datenschutzerklärung).
3. IT und Informationssicherheit: Welche Ziele aus dem Dienstnetz erreichbar sein dürfen (Vertex AI in der EU, ggf. Transkribus); ob lokale Modellserver erlaubt sind.
4. Personalvertretung beteiligen, wenn Beschäftigte die Anwendung nutzen.
5. Eine eigene Datenschutzerklärung veröffentlichen. Die mitgelieferte `datenschutz.html` beschreibt nur die private Website und passt nicht für eine Dienststelle.

## 3. Google-Cloud-Projekt

1. Projekt anlegen, Rechnungskonto verknüpfen, Vertex AI API einschalten.
2. **Harter Not-Aus:** „Abrechnung“ → „Budgets und Limits“ → „Budget erstellen“ → „Erzwingung der Ausgabenobergrenze“, Umfang: Projekt und Dienst „Vertex AI API“, Betrag z. B. 20 € im Monat. Bei Erreichen nimmt Google keine Anfragen mehr an. Eine normale Budgetwarnung stoppt dagegen nichts.
3. Region: für Unterlagen, die in der EU bleiben sollen, `eu` oder eine EU-Region (`europe-west3` Frankfurt, `europe-west4` Niederlande), nie `global`.
4. API-Schlüssel anlegen und auf die Vertex AI API beschränken. Der Schlüssel ist wie ein Passwort: nicht weitergeben, nicht in Dateien oder E-Mails speichern.

## 4. Was in die Cloud darf

Das Programm fragt vor jedem Auftrag die Entstehungszeit ab. Unterlagen bis zum Grenzjahr (laufendes Jahr minus 150, 2027 also 1877) dürfen ohne Einzelprüfung in die Cloud. Bei jüngeren Unterlagen mit personenbezogenen Daten, Verschlusssachen oder geschützten Werken bleibt die Verarbeitung lokal (Modus „nur lokal“ mit LM Studio oder Ollama), sofern keine Einzelprüfung etwas anderes ergibt.

## 5. Optional: Batch über Vertex AI (halber Preis)

1. Einen Cloud-Storage-Bucket anlegen, für Gemini 4 als Multiregion „EU“ (die Modelle gibt es nicht in einzelnen EU-Regionen; ein Bucket in nur einer Region passt dann nicht zum EU-weiten Batch), für ältere Modelle in der Region der Instanz; öffentlicher Zugriff verhindert, vorläufiges Löschen abgeschaltet (Aufbewahrungsdauer 0 Tage, sonst bleiben gelöschte Dateien 7 Tage wiederherstellbar), Lebenszyklusregel „Objekte nach 3 Tagen löschen“.
2. Dem Vertex-AI-Dienstkonto des Projekts Lese- und Schreibrechte auf den Bucket geben.
3. Das Programm selbst bauen und dabei nur den eigenen Bucket freigeben (die öffentliche Fassung lässt seit 1.3.17 ganz Cloud Storage zu; mit dieser Bauvariable gilt nur noch Ihr Bucket):
   `TP_ZUSATZ_VERBINDUNGEN="https://storage.googleapis.com/upload/storage/v1/b/BUCKET/ https://storage.googleapis.com/storage/v1/b/BUCKET/" python3 baue.py programm.html`
4. Im Programm: Dienst „Vertex AI“, Projekt-ID, Region „eu“ (EU-weit, für Gemini 4) oder eine feste EU-Region wie `europe-west3`, Batch anhaken, Bucket und ein Zugangstoken (`gcloud auth print-access-token`, gilt eine Stunde) eintragen. Das Programm löscht Auftrag und Dateien 48 Stunden nach dem Abholen.

## 6. Sicherheit im Betrieb

- Die Versionsprüfung über `status.json` nicht abschalten: Darüber kann eine fehlerhafte Version gesperrt werden.
- Sicherheitslücken vertraulich melden, siehe `SECURITY.md`.

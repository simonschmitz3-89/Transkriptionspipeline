"""Baut lesemaschine/index.html aus vorlage.html und regeln/transkription.md.

Aufruf (aus dem Repo-Ordner):  python lesemaschine/baue.py

Setzt den freigegebenen Systemprompt, die beiden Abkürzungsmodi und den Nachkorrektur-Prompt
(regeln/nachkorrektur.md) wörtlich ein, damit die
Lesemaschine dieselben Regeln nutzt wie die Pipeline. Nach jeder neuen Regelversion erneut
ausführen und index.html mit committen.
"""
import json
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
# Im Projekt-Repo liegt regeln/ eine Ebene höher, im öffentlichen Repo „lesemaschine“ daneben.
REGELORDNER = HIER / "regeln" if (HIER / "regeln").is_dir() else HIER.parent / "regeln"
REGELN = REGELORDNER / "transkription.md"
REGELN_K = REGELORDNER / "nachkorrektur.md"   # Stufe 4, wie pipeline/nachkorrektur.py
REGELN_L = REGELORDNER / "lernkartei.md"      # Lernkartei-Zusatz (freigegeben 6.12.2026)
REGELN_KH = REGELORDNER / "nachkorrektur_htr.md"   # Stufe 4 hinter einer HTR-Erstlesung (Transkribus), HTR-Regel 2.0


def codeblock_nach(text: str, ueberschrift: str) -> str:
    """Erster ```-Block nach der Zeile, die `ueberschrift` enthält."""
    pos = text.find(ueberschrift)
    if pos < 0:
        sys.exit(f"Abschnitt nicht gefunden: {ueberschrift}")
    m = re.search(r"```\n(.*?)\n```", text[pos:], re.S)
    if not m:
        sys.exit(f"Kein Codeblock nach: {ueberschrift}")
    return m.group(1)


def main():
    md = REGELN.read_text(encoding="utf-8")
    md_k = REGELN_K.read_text(encoding="utf-8")
    md_l = REGELN_L.read_text(encoding="utf-8")
    version = re.search(r"\*\*Regelversion:\*\*\s*([\d.]+)", md).group(1)
    version_k = re.search(r"\*\*Regelversion:\*\*\s*([\d.]+)", md_k).group(1)
    regeln = {
        "version": version,
        "systemprompt": codeblock_nach(md, "## Systemprompt"),
        "modi": {
            "buchstabenbestand": codeblock_nach(md, "**Modus `buchstabenbestand`:**"),
            "aufloesen": codeblock_nach(md, "**Modus `aufloesen`:**"),
        },
        "version_nachkorrektur": version_k,
        "nachkorrektur": codeblock_nach(md_k, "## Systemprompt"),
        "version_lernkartei": re.search(r"\*\*Regelversion:\*\*\s*([\d.]+)", md_l).group(1),
        "lernkartei": codeblock_nach(md_l, "## Systemprompt"),
    }
    if REGELN_KH.exists():
        md_kh = REGELN_KH.read_text(encoding="utf-8")
        regeln["version_nachkorrektur_htr"] = re.search(r"\*\*Regelversion:\*\*\s*([\d.]+)", md_kh).group(1)
        regeln["nachkorrektur_htr"] = codeblock_nach(md_kh, "## Systemprompt")
    if "{LISTE}" not in regeln["lernkartei"]:
        sys.exit("Platzhalter {LISTE} fehlt in regeln/lernkartei.md")
    for platzhalter in ("{PDF_SEITE}", "{JAHRHUNDERT}", "{ABKUERZUNGSMODUS}"):
        if platzhalter not in regeln["systemprompt"]:
            sys.exit(f"Platzhalter fehlt im Systemprompt: {platzhalter}")
    vorlage = (HIER / "vorlage.html").read_text(encoding="utf-8")
    marke = "/*__REGELN__*/null"
    if marke not in vorlage:
        sys.exit("Marke /*__REGELN__*/null fehlt in vorlage.html")
    # </script> im Text würde den Skriptblock beenden — vorsorglich maskieren
    daten = json.dumps(regeln, ensure_ascii=False, indent=1).replace("</", "<\\/")
    # pdf.js (Apache-2.0) einbetten, damit PDFs ohne Zugriff auf ein CDN verarbeitet werden können
    pdfjs = HIER / "vendor" / "pdfjs-3.11.174"
    eingebettet = ""
    for el_id, datei in (("pdfjsHaupt", "pdf.min.js"), ("pdfjsWorker", "pdf.worker.min.js")):
        code = (pdfjs / datei).read_text(encoding="utf-8")
        if "</script" in code.lower():
            sys.exit(f"{datei} enthält </script — kann nicht eingebettet werden")
        eingebettet += f'<script type="text/plain" id="{el_id}">{code}</script>\n'
    html = vorlage.replace(marke, daten).replace("<!--__PDFJS__-->", eingebettet)
    # Baustand sichtbar im Kopf, damit man erkennt, ob die neueste Version geladen ist
    from datetime import datetime
    from zoneinfo import ZoneInfo
    html = html.replace("__BAUSTAND__", datetime.now(ZoneInfo("Europe/Berlin")).strftime("%d.%m.%Y, %H:%M Uhr"))
    # Versionsnummer (aus WERKZEUG in vorlage.html) sichtbar im Kopf und auf der Startseite (Simon, 25.12.2026)
    import re as _rv
    mv = _rv.search(r'const WERKZEUG = "Transkriptionspipeline (\d+(?:\.\d+)+)"', vorlage)
    programmversion = mv.group(1) if mv else "?"
    html = html.replace("__VERSION__", programmversion)
    ziel = sys.argv[1] if len(sys.argv) > 1 else "index.html"   # öffentliches Repo: programm.html
    (HIER / ziel).write_text(html, encoding="utf-8")
    # Startseite (index.html) zieht Stand und Dateigröße automatisch nach, damit sie zum Programm passt
    import re as _re
    idx = HIER / "index.html"
    if idx.exists() and ziel == "programm.html":
        groesse = f"{(HIER / ziel).stat().st_size / 1e6:.1f}".replace(".", ",")
        jetzt = datetime.now(ZoneInfo("Europe/Berlin")).strftime("%d.%m.%Y, %H:%M Uhr")
        t = idx.read_text(encoding="utf-8")
        t = _re.sub(r"(?:Prototyp|Version) [\d.]+ vom [^·<]+", f"Version {programmversion} vom {jetzt} ", t, count=1)
        t = _re.sub(r"eine Datei, [\d,]+ MB", f"eine Datei, {groesse} MB", t, count=1)
        idx.write_text(t, encoding="utf-8")
    print(f"{ziel} gebaut — Version {programmversion}, Regelversion {version}, "
          f"Nachkorrektur {version_k}, Lernkartei {regeln['version_lernkartei']}, Systemprompt {len(regeln['systemprompt'])} Zeichen")


if __name__ == "__main__":
    main()

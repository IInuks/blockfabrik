# Blockfabrik Auslastung

Sammelt alle 10 Minuten während der Öffnungszeiten die Auslastung der Blockfabrik Wien
und zeigt sie als App am Handy: Verlauf pro Wochentag, Wochen-Heatmap und die besten Zeiten.

- **Sammler:** GitHub Action (`.github/workflows/collect.yml` + `collect.py`). Läuft in der Cloud,
  auch wenn dein Handy aus ist. Speichert alles in `occupancy.csv` im Branch `data`.
- **App:** `index.html` über GitHub Pages, am Android-Handy installierbar wie eine echte App.
- Kostenlos (öffentliches Repo).

## Einrichten (ca. 5 Minuten, am besten am Computer)

1. Melde dich auf github.com an und lege ein **neues öffentliches Repository** an, z. B. `blockfabrik`.
2. Klicke auf **„uploading an existing file"** und zieh **alle Dateien aus diesem ZIP** hinein,
   auch den Ordner `.github`. Dann klicke auf **Commit changes**.
   *Falls der Ordner `.github` nicht mit hochgeladen wird* (manche Browser blenden ihn aus): klicke auf
   **Add file → Create new file**, tippe als Namen `.github/workflows/collect.yml` ein und füge den Inhalt der Datei ein.
3. Öffne **Settings → Actions → General → Workflow permissions** und stelle **„Read and write permissions"** ein. Dann **Save**.
4. Öffne **Actions → „Auslastung sammeln" → Run workflow**. Nach ca. 30 Sekunden sollte der Lauf grün sein
   (im Log steht z. B. `Di 18:20: 87/200 = 43.5%`).
5. Öffne **Settings → Pages**, wähle bei *Source* **Deploy from a branch**, Branch **main**, Ordner **/ (root)** und klicke auf **Save**.
   Nach 1–2 Minuten ist die App unter `https://<dein-name>.github.io/blockfabrik/` erreichbar.
6. Öffne die Adresse am Android-Handy in Chrome, tippe auf **⋮ → Zum Startbildschirm hinzufügen / App installieren**.

Ab jetzt sammelt der Job automatisch. Brauchbare Kurven gibt es nach ca. 1–2 Wochen, gute nach 4+ Wochen.

## Gut zu wissen

- GitHub startet geplante Jobs manchmal ein paar Minuten zu spät. Das ist für die Statistik egal.
- GitHub pausiert geplante Jobs, wenn ein öffentliches Repo 60 Tage keine Aktivität hat. Falls das
  passiert, schickt GitHub eine Mail; dann einfach unter *Actions* wieder aktivieren.
- Wenn die Blockfabrik ihren Zähler wechselt, schlägt der Job fehl (rotes X unter *Actions*). Die
  Quell-URL kannst du dann ohne Code-Änderung unter **Settings → Secrets and variables → Actions → Variables**
  als `BOULDERADO_URL` setzen.
- Vorschau ohne echte Daten: `https://<dein-name>.github.io/blockfabrik/?demo`
- Die Messungen sind öffentlich einsehbar (öffentliches Repo).

Inoffizielles Hobby-Projekt, nicht mit der Blockfabrik verbunden.

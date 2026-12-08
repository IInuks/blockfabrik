#!/usr/bin/env python3
"""Fragt die aktuelle Auslastung der Blockfabrik ab und haengt sie an eine CSV an.

Aufruf:  python collect.py <pfad/zur/occupancy.csv>
Quelle:  Boulderado-Besucherzaehler (liefert JSON wie {"counter": 87, "maxcount": 200}).
         Die URL kann ueber die Umgebungsvariable BOULDERADO_URL ueberschrieben werden.
"""
import csv
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

DEFAULT_URL = (
    "https://www.boulderado.de/boulderadoweb/gym-clientcounter/index.php?mode=get"
    "&token=eyJhbGciOiJIUzI1NiIsICJ0eXAiOiJKV1QifQ."
    "eyJjdXN0b21lciI6IkJsb2NrZmFicmlrV2llbiJ9."
    "yymz1Eg_-jX28iMdaq1aGVb0iD4-29uWVkuxZd7a_9U&raw=1"
)
URL = os.environ.get("BOULDERADO_URL") or DEFAULT_URL
VIENNA = ZoneInfo("Europe/Vienna")

# Oeffnungszeiten (Minuten seit Mitternacht): Mo-Fr 7:30-23:00, Sa/So 7:30-22:00
OPEN = 7 * 60 + 30
CLOSE_WEEKDAY = 23 * 60
CLOSE_WEEKEND = 22 * 60
FIELDS = ["timestamp_utc", "counter", "maxcount", "percent"]


def is_open(now_local: datetime) -> bool:
    minutes = now_local.hour * 60 + now_local.minute
    close = CLOSE_WEEKEND if now_local.weekday() >= 5 else CLOSE_WEEKDAY
    # 5 Minuten Puffer an beiden Enden
    return OPEN - 5 <= minutes <= close + 5


def fetch() -> dict:
    last_err = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(URL, headers={"User-Agent": "blockfabrik-auslastung/1.0"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as err:  # noqa: BLE001
            last_err = err
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"Abfrage fehlgeschlagen: {last_err}")


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    now = datetime.now(timezone.utc)
    if not is_open(now.astimezone(VIENNA)) and not os.environ.get("FORCE"):
        print("Halle geschlossen - nichts zu tun.")
        return 0

    data = fetch()
    try:
        counter = int(data["counter"])
        maxcount = int(data["maxcount"])
    except (KeyError, TypeError, ValueError):
        print(f"Unerwartetes Antwortformat: {data!r}", file=sys.stderr)
        return 1
    if maxcount <= 0:
        print(f"Ungueltiges maxcount: {data!r}", file=sys.stderr)
        return 1
    percent = round(counter / maxcount * 100, 1)

    new_file = not os.path.exists(path) or os.path.getsize(path) == 0
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(FIELDS)
        writer.writerow([now.strftime("%Y-%m-%dT%H:%M:%SZ"), counter, maxcount, percent])
    print(f"{now.astimezone(VIENNA):%a %H:%M}: {counter}/{maxcount} = {percent}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())

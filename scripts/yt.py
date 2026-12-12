"""Consulta el canal de YouTube y escribe out/youtube.json (la clave llega por la variable YT_KEY)."""
import datetime
import json
import os
import urllib.request

CANAL = os.environ.get("CANAL", "UCbm_Jprc7JWLzeX54qQj1wQ")
url = ("https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&id=%s&key=%s"
       % (CANAL, os.environ["YT_KEY"]))
with urllib.request.urlopen(url, timeout=30) as r:
    c = json.load(r)["items"][0]
s = c["statistics"]
out = {
    "canal": c["snippet"]["title"],
    "handle": c["snippet"].get("customUrl", ""),
    "suscriptores": int(s.get("subscriberCount", 0)),
    "ocultos": bool(s.get("hiddenSubscriberCount", False)),
    "videos": int(s.get("videoCount", 0)),
    "vistas": int(s.get("viewCount", 0)),
    "actualizado": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}
os.makedirs("out", exist_ok=True)
json.dump(out, open("out/youtube.json", "w"), ensure_ascii=False)
print("youtube.json:", out["canal"], out["suscriptores"], "suscriptores")

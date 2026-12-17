"""Lista las películas de Jellyfin que necesitan subtítulo en español.

Salta una película si ya tiene subtítulo español (embebido o externo) o si su
audio principal es español (se toma como idioma original). Imprime una ruta
de carpeta por línea.
"""
import json, sys, urllib.request

BASE, USER, PW = sys.argv[1], sys.argv[2], sys.argv[3]
AUTH = 'MediaBrowser Client="lab", Device="cli", DeviceId="lab-subs", Version="1"'
SPA = {"spa", "es", "esp"}

def call(path, data=None, token=None):
    h = {"Authorization": AUTH + (f', Token="{token}"' if token else ""), "Content-Type": "application/json"}
    r = urllib.request.Request(BASE + path, data=json.dumps(data).encode() if data else None, headers=h)
    return json.load(urllib.request.urlopen(r, timeout=60))

a = call("/Users/AuthenticateByName", {"Username": USER, "Pw": PW})
tok, uid = a["AccessToken"], a["User"]["Id"]
items = call(f"/Users/{uid}/Items?IncludeItemTypes=Movie&Recursive=true&Fields=Path,MediaStreams", token=tok)["Items"]
stats = {"total": 0, "ya_tiene_sub": 0, "audio_es": 0, "sin_info_audio": 0, "falta": 0}
for it in items:
    stats["total"] += 1
    streams = it.get("MediaStreams") or []
    subs = [s for s in streams if s["Type"] == "Subtitle"]
    audio = [s for s in streams if s["Type"] == "Audio"]
    if any((s.get("Language") or "").lower() in SPA for s in subs):
        stats["ya_tiene_sub"] += 1; continue
    main = next((s for s in audio if s.get("IsDefault")), audio[0] if audio else None)
    lang = ((main or {}).get("Language") or "").lower()
    if lang in SPA:
        stats["audio_es"] += 1; continue
    if not lang:
        stats["sin_info_audio"] += 1  # se procesa igual, pero se informa
    stats["falta"] += 1
    print(it["Path"])
print(json.dumps(stats), file=sys.stderr)
